"""Late buyers against earlier ones, and why Allegiant runs the other way (docs/plan.md, section 8).

Late is up to 21 days before the trip and middle is 22 to 90 days. Everything here compares the same airline,
route and month, so a different mix of routes cannot be the reason for a gap.
"""
from __future__ import annotations

import pandas as pd

from . import ahead as A
from . import tables

BINS = (0, 0.7, 0.8, 0.9, 1.01)                     # share of seats filled


def pairs(d: pd.DataFrame, *more: str) -> pd.DataFrame:
    """Each airline, route and month with enough passengers in both windows: late and middle fares side by side."""
    key = ["airline", "month", "a", "b", *more]
    d = d[d.pax >= A.MIN_GRADE].set_index(key)
    j = d[d.win == "21AP"][["pax", "fare"]].join(d[d.win == "2290"][["pax", "fare"]], how="inner", lsuffix="_late", rsuffix="_middle")
    return j.reset_index()


def gap(p: pd.DataFrame) -> pd.Series:
    """What late buyers paid over what they would have paid at the middle window's fares, and how often it was less."""
    return pd.Series({"gap": (p.pax_late * p.fare_late).sum() / (p.pax_late * p.fare_middle).sum() - 1, "lower": (p.fare_late < p.fare_middle).mean(), "cells": len(p)})


def by(p: pd.DataFrame, *cols: str) -> pd.DataFrame:
    return pd.DataFrame({k if len(cols) > 1 else k[0]: gap(g) for k, g in p.groupby(list(cols))}).T


def ticket_kinds(flows: pd.DataFrame) -> pd.DataFrame:
    """The flows added up over both directions, with one-way tickets and round trips kept apart."""
    f = flows.assign(a=flows[["origin", "dest"]].min(axis=1), b=flows[["origin", "dest"]].max(axis=1))
    f = f.groupby(["month", "airline", "a", "b", "win", "one_way"], as_index=False)[["pax", "dollars"]].sum()
    return f.assign(fare=f.dollars / f.pax)


def by_how_full(p: pd.DataFrame, t100: pd.DataFrame) -> pd.DataFrame:
    """The gap by the share of the route's seats that were filled that month."""
    j = p.merge(t100[["month", "a", "b", "seats", "flown"]], on=["month", "a", "b"])
    return pd.DataFrame({f"{b.left:.0%} to {min(b.right, 1):.0%}": gap(g) for b, g in j.groupby(pd.cut(j.flown / j.seats, BINS), observed=True)}).T


def flat_tax(con, airline: str = "G4") -> pd.DataFrame:
    """The part of the tax that does not depend on the fare, each way, by window.

    The federal ticket tax is 7.5% of the airline's own part, and the rest is flat fees. If one window's prices held
    untaxed extras such as bags, this would come out lower there.
    """
    files = ",".join(f"'{r.path.as_posix()}'" for r in tables.on_record().values())
    con.execute("create or replace temp view legs as " + tables.legs_sql(f"read_parquet([{files}])", clean=True))
    q = f"select win, count(*) as tickets, median(tax - 0.075 * (fare - tax)) as flat, avg(fare - tax) as own from legs where why is null and airline = '{airline}' group by win order by win"
    return con.execute(q).fetchdf().set_index("win")


def mix(fares: pd.DataFrame, airline: str, a: str, b: str, month: int) -> pd.Series:
    """The share of one route's tickets in each window."""
    d = fares[(fares.airline == airline) & (fares.a == a) & (fares.b == b) & (fares.month == month)].set_index("win").pax
    return (d / d.sum()).reindex(list(tables.WINDOWS)).fillna(0.0)

