"""Forecasts saved before the government's numbers come out (docs/plan.md, section 7).

A saved forecast is two files that are never written again: the forecast itself, and a record of the day it was
made, what it was made from and the SHA-256 of the first file.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import subprocess
from pathlib import Path

import numpy as np
import pandas as pd

from . import ahead as A
from . import config, grade, models, outside, tables

WINDOW_NAMES = {"21AP": "0-21 days", "2290": "22-90 days", "91UP": "91+ days"}
COLUMNS = ["month", "airline", "airport_1", "airport_2", "booking_window", "passengers_last_month", "fare_last_month", "rule_last_month_moved", "forecast", "low", "high",
           "other_steady", "other_trees", "other_blend"]         # the other methods, saved so they can be graded fairly too


def sha256(path: Path) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def folder(month: int) -> Path:
    return config.FORECASTS / f"{month // 100}-{month % 100:02d}"


def _commit() -> str:
    try:
        return subprocess.run(["git", "rev-parse", "HEAD"], cwd=config.ROOT, capture_output=True, text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return ""


def make(known: A.Known, month: int, past: pd.DataFrame, method: str) -> pd.DataFrame:
    """The forecast table for one month, with its ranges. `past` is the test's own forecasts and what happened."""
    history = []
    t = models.FIRST_TARGET
    while t < month:
        history.append(models.with_answers(models.prepare(known, t), known.before(A.shift(t, 1))))
        t = A.shift(t, 1)
    now = models.prepare(known, month)
    f = np.exp(models.fit_and_forecast(history, now).astype(float))
    d = now.x[["month", *A.KEY, "n_last"]].join(f)
    d = d.join(grade.ranges(past[past.month < month], d, method))
    out = pd.DataFrame({"month": d.month, "airline": d.airline, "airport_1": d.a, "airport_2": d.b, "booking_window": d.win.map(WINDOW_NAMES), "passengers_last_month": d.n_last.astype(int),
                        "fare_last_month": d.last_month, "rule_last_month_moved": d.moved, "forecast": d[method], "low": d.low, "high": d.high,
                        "other_steady": d.steady, "other_trees": d.trees, "other_blend": d.blend})
    return out.sort_values(["airline", "airport_1", "airport_2", "booking_window"], ignore_index=True)[COLUMNS]


def summary(f: pd.DataFrame) -> dict:
    """The forecast in a few numbers, weighted by last month's passengers."""
    def one(g):
        w = g.passengers_last_month
        a, b = float(np.average(g.fare_last_month, weights=w)), float(np.average(g.forecast, weights=w))
        return {"groups": len(g), "fare_last_month": round(a, 2), "forecast": round(b, 2), "change": round(b / a - 1, 4)}
    return {"all": one(f)} | {w: one(g) for w, g in f.groupby("booking_window")}


def write(known: A.Known, month: int, past: pd.DataFrame, method: str, scores: dict, expected: str) -> dict:
    """Save month's forecast. Refuses if one is there already, or if the month is already public."""
    out = folder(month)
    if out.exists():
        raise FileExistsError(f"{out.name} already has a saved forecast, and saved forecasts are never changed")
    if known.fares.month.max() >= month:
        raise ValueError(f"the tickets for {month} are already here, so this would not be a forecast")
    if known.fares.month.max() != A.shift(month, -1):
        raise ValueError(f"the month before {month} is missing")
    f = make(known, month, past, method)
    if f[["forecast", "low", "high"]].isna().any().any() or not (f.low < f.forecast).all() or not (f.forecast < f.high).all():
        raise ValueError("a forecast is missing or outside its own range")
    csv = out / "forecast.csv"
    config.save_text(csv, f.to_csv(index=False, float_format="%.2f", lineterminator="\n"))
    k = known.before(month)
    record = {"month": month, "saved_at": dt.datetime.now().astimezone().isoformat(timespec="seconds"), "expected_release": expected, "method": method,
              "sha256": sha256(csv), "groups": len(f), "summary": summary(f), "test_scores": scores,
              "made_from": {"tickets": [{"file": r.file, "parquet_sha256": json.loads((config.RELEASES / r.file.replace(".zip", ".json")).read_text(encoding="utf-8"))["parquet_sha256"]}
                                        for r in tables.on_record().values() if r.month < month],
                            "t100_through": int(k.t100.month.max()), "t100_sha256": hashlib.sha256(k.t100.sort_values(["month", "a", "b"]).to_csv(index=False, lineterminator="\n").encode()).hexdigest(),
                            "index_and_fuel_through": int(k.index.index.max()), "index_file_sha256": sha256(outside.SERIES), "code_commit": _commit()},
              "graded_against": "the first release of this month's tickets, on groups with at least 50 passengers in it"}
    config.save_text(out / "record.json", json.dumps(record, indent=1) + "\n")
    return record


def check(month: int) -> bool:
    """Whether a saved forecast still matches its own record."""
    return json.loads((folder(month) / "record.json").read_text(encoding="utf-8"))["sha256"] == sha256(folder(month) / "forecast.csv")
