"""Runs the queries in sql/ and compares what they give with the registry (docs/plan.md, amendment 34).

The queries answer the project's questions a second time, written separately from the Python that made the numbers.
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd

from . import config, report, tables
from .cases import ROUTES
from .results import Results

FOLDER = config.ROOT / "sql"
NAMES = ("fares_table", "late_against_early", "review_by_dollars", "routes_entered_or_left", "grade_a_forecast", "three_routes")
CODE = {v: k for k, v in report.NAMES.items()}
TOTALS = {"all nine months": "all", "August and September": "second"}
CLOSE = 1e-9


def files(releases=None) -> dict[str, list[Path]]:
    """Which files each name in sql/setup.sql stands for."""
    releases = releases or tables.on_record()
    return {"tickets": [r.path for r in releases.values()], "fares": [tables.paths(r, clean=True)[0] for r in releases.values()], "normal_fares": [config.TABLES / "normal.parquet"],
            "forecasts": [report.WALKS["clean"]], "flights": [config.TABLES / "t100_operators" / f"{y}.parquet" for y in range(2024, max(releases) // 100 + 1)], "sellers": [config.TABLES / "sold_by.parquet"]}


def ready(where: dict[str, list[Path]], con=None):
    """A connection that knows the names."""
    con = con or config.connect()
    for name, paths in where.items():
        con.execute(f"set variable {name} = [{', '.join(repr(Path(p).as_posix()) for p in paths)}]")
    con.execute((FOLDER / "setup.sql").read_text(encoding="utf-8"))
    return con


def run(con, name: str) -> pd.DataFrame:
    return con.execute((FOLDER / f"{name}.sql").read_text(encoding="utf-8")).fetchdf()


def pairs(name: str, d: pd.DataFrame, r: Results) -> list[tuple[str, float, float]]:
    """Every number of a query's that the registry also has: the key, the query's number and the registry's."""
    v = lambda k: r.entries[k]["value"]                                                                       # noqa: E731
    out: list[tuple[str, float, float]] = []
    add = lambda key, got: out.append((key, float(got), float(v(key))))                                        # noqa: E731
    if name == "fares_table":
        add("tickets.kept", d.passengers.sum())
    if name == "late_against_early":
        for x in d.itertuples():
            add(f"late.{CODE[x.airline]}.gap", x.late_buyers_paid_more)
            add(f"late.{CODE[x.airline]}.lower", x.share_where_late_was_cheaper)
    if name == "review_by_dollars":
        for x in d.head(5).itertuples():
            k = f"review.dollars.{x.place}"
            if (CODE[x.airline], f"{x.airport_1}-{x.airport_2}") != (v(f"{k}.airline"), v(f"{k}.route")):
                raise ValueError(f"{k} is {v(f'{k}.route')} in the registry and {x.airport_1}-{x.airport_2} here")
            for key, got in (("fare", x.fare), ("normal", x.normal_fare), ("gap", x.gap), ("dollars", x.dollars_from_normal)):
                add(f"{k}.{key}", got)
    if name == "routes_entered_or_left":
        n = d.groupby(["what", "kind"]).size()
        for key, what, kind in (("entry.new", "entered", "new"), ("entry.seasonal", "entered", "back for the season"), ("exit.lasting", "left", "for good"), ("exit.seasonal", "left", "gone for the season")):
            add(f"rivals.count.{key}", n.get((what, kind), 0))
    if name == "grade_a_forecast":
        for x in d.itertuples():
            k = f"clean.test.{TOTALS.get(x.period, x.period)}"
            for key, got in (("regression", x.forecast_missed_by), ("last_month", x.last_months_fare_missed_by), ("moved", x.moved_fare_missed_by)):
                if pd.notna(got):
                    add(f"{k}.{key}", got)
                elif f"{k}.{key}" in r.entries:
                    raise ValueError(f"{k}.{key} is in the registry and blank here")
    if name == "three_routes":
        mine = {(a, b): me for me, a, b in ROUTES}
        for x in d.itertuples():
            me, code = mine[x.airport_1, x.airport_2], CODE[x.airline]
            k, tail = f"three.{me}.with.{code}", "" if x.year == max(d.year) else "_ago"
            for key, got in (("fare", x.fare), ("gap", x.gap_from_normal), ("passengers", x.nonstop_tickets)):
                add(f"{k}.{key}{tail}", got)
            change = f"three.{me}.passengers_change" if code == me else f"{k}.passengers_change"
            if pd.notna(x.change_in_tickets):
                add(change, x.change_in_tickets)
    return out


def wrong(checked: list[tuple[str, float, float]]) -> list[str]:
    return [f"{k}: {got} here and {had} in the registry" for k, got, had in checked if not abs(got - had) <= CLOSE * max(1.0, abs(had))]
