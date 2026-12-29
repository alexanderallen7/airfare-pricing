"""Grades for saved forecasts, once the government's numbers are out (docs/plan.md, sections 6 and 7, amendment 21).

A forecast is graded on the numbers in its own file, against the first release of its month, in the table of fares
it was made from. That grade is written once. A later release is graded too, next to it.
"""
from __future__ import annotations

import datetime as dt
import json
from pathlib import Path

import numpy as np
import pandas as pd

from . import ahead as A
from . import bts, config, grade, saved, tables

GRADES = config.ROOT / "grades"
FORECASTS = ("forecast", "fare_last_month", "rule_last_month_moved", "other_steady", "other_trees", "other_blend")
KEY = ["airline", "airport_1", "airport_2", "booking_window"]


def actuals(fares: pd.DataFrame) -> pd.DataFrame:
    """One month of the fares table under the forecast file's own column names."""
    d = fares.rename(columns={"a": "airport_1", "b": "airport_2", "fare": "actual"})
    return d.assign(booking_window=d.win.map(saved.WINDOW_NAMES))[[*KEY, "pax", "actual"]]


def join(forecast: pd.DataFrame, fares: pd.DataFrame) -> pd.DataFrame:
    """Every forecast next to what happened. A group nobody flew has no passengers and no fare."""
    d = forecast.merge(actuals(fares), on=KEY, how="left", validate="one_to_one")
    return d.assign(pax=d.pax.fillna(0).astype(int))


def score(forecast: pd.DataFrame, fares: pd.DataFrame) -> dict:
    """The grade of one forecast file on one release."""
    d = join(forecast, fares)
    g = grade.graded(d)
    if not len(g):
        raise ValueError("nothing to grade")
    miss = lambda q, m: float(np.average((q[m] / q.actual - 1).abs(), weights=q.pax))                          # noqa: E731
    e = g.forecast / g.actual - 1
    inside = (g.actual >= g.low) & (g.actual <= g.high)
    out = {"forecasts": len(d), "graded": len(g), "too_few_passengers": int((d.pax.between(1, A.MIN_GRADE - 1)).sum()), "not_flown": int((d.pax == 0).sum()), "passengers": int(g.pax.sum()),
           "miss": {m: miss(g, m) for m in FORECASTS if g[m].notna().all()}, "dollars": float(np.average((g.forecast - g.actual).abs(), weights=g.pax)),
           "within_10_percent": float(np.average(e.abs() <= 0.10, weights=g.pax)), "signed": float(np.average(e, weights=g.pax)), "ranges_held": float(inside.mean()),
           "average_forecast": float(np.average(g.forecast, weights=g.pax)), "average_actual": float(np.average(g.actual, weights=g.pax)), "average_last_month": float(np.average(g.fare_last_month, weights=g.pax))}
    for rule in ("fare_last_month", "rule_last_month_moved"):
        if rule in out["miss"]:
            c = grade.compare(g, "forecast", rule)
            out[f"against_{rule}"] = {k: c[k] for k in ("gap", "low", "high", "better", "airline_months")}
    mean = lambda q, m: float(np.average(q[m], weights=q.pax))                                                # noqa: E731
    out["by_window"] = {w: {m: miss(q, m) for m in ("forecast", "fare_last_month")} | {"graded": len(q), "average_forecast": mean(q, "forecast"), "average_actual": mean(q, "actual")} for w, q in g.groupby("booking_window")}
    out["by_airline"] = {a: {m: miss(q, m) for m in ("forecast", "fare_last_month")} | {"graded": len(q)} for a, q in g.groupby("airline") if len(q) >= 50}
    return out


def releases_of(month: int) -> list[bts.Release]:
    """Every release of a month on record, oldest first."""
    r = [bts.parse_name(json.loads(p.read_text(encoding="utf-8"))["file"]) for p in config.RELEASES.glob("DB1C*.json")]
    return sorted((x for x in r if x.month == month), key=lambda x: x.number)


def path(name: str) -> Path:
    return GRADES / f"{name}.json"


def grade_one(entry: dict) -> dict | None:
    """Grade one saved forecast if its month is here. The first grade is kept as it was, and only the newest release's is redone."""
    found = releases_of(entry["month"])
    if not found:
        return None
    if not saved.check(entry["name"]):
        raise ValueError(f"{entry['name']} no longer matches its own record")
    f = pd.read_csv(saved.folder(entry["name"]) / "forecast.csv")
    clean = entry["table"] == "clean"
    old = json.loads(path(entry["name"]).read_text(encoding="utf-8")) if path(entry["name"]).exists() else {}
    out = {"name": entry["name"], "month": entry["month"], "table": entry["table"]}
    for part, r in (("first_release", found[0]), ("latest_release", found[-1])):
        if old.get(part, {}).get("file") == r.file or (part == "first_release" and old):
            out[part] = old[part]
            continue
        tables.ensure(r, clean=clean)
        out[part] = {"file": r.file, "release": r.number, "graded_on": dt.date.today().isoformat()} | score(f, pd.read_parquet(tables.paths(r, clean)[0]))
    config.save_text(path(entry["name"]), json.dumps(out, indent=1) + "\n")
    return out


def grade_all() -> list[dict]:
    return [g for g in map(grade_one, saved.index()) if g]
