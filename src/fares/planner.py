"""How many routes and weeks a price test needs (docs/plan.md, section 12 and amendment 28).

The files are monthly, so what happens from week to week is an assumption, stated wherever a result is shown.
site/js/planner.js is the same code for the browser.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from .demand import shift

LEAST, APART, WEEKS = 100, range(1, 7), 4                        # a month is taken as four weeks
CARRY = {"none": 0.0, "half": 0.5, "most": 0.8}                      # how much of a week's noise is still there a week later
NEED = 1.959963984540054 + 0.8416212335729143                          # 5% level, 80% of the time
SAMPLE = 0.40
OUTCOMES = ("passengers", "fare", "revenue")


def by_route(fares: pd.DataFrame) -> pd.DataFrame:
    """Each airline's passengers, fare and revenue on a route and month, in logs, with the variance the 40% sample adds."""
    f = fares[fares.a != fares.b]
    f = f.assign(x=f.fare * f.pax, v=(f.sd ** 2 + f.fare ** 2) * f.pax)
    g = f.groupby(["month", "airline", "a", "b"], as_index=False)[["pax", "x", "v"]].sum()
    g = g[g.pax >= LEAST]
    mean = g.x / g.pax
    spread = (g.v / g.pax - mean ** 2).clip(lower=0) / mean ** 2
    left = 1 - SAMPLE
    return g.assign(passengers=np.log(g.pax), fare=np.log(mean), revenue=np.log(g.x), s_passengers=left / g.pax, s_fare=left * spread / g.pax, s_revenue=left * (1 + spread) / g.pax)


def spreads(d: pd.DataFrame, outcome: str) -> dict[int, float]:
    """Variance of the change over 1 to 6 months between an airline's routes, less what the sample adds. One airline at a time."""
    out = {}
    y = d.set_index(["month", "a", "b"])
    for k in APART:
        was = y.assign(m=[shift(m, k) for m in y.index.get_level_values("month")]).reset_index().set_index(["m", "a", "b"])
        j = y.join(was[[outcome, f"s_{outcome}"]].rename_axis(["month", "a", "b"]), rsuffix="_was", how="inner")
        c = j[outcome] - j[f"{outcome}_was"]
        n = c.groupby(level="month").transform("size")
        c = (c - c.groupby(level="month").transform("mean"))[n > 5] * np.sqrt(n[n > 5] / (n[n > 5] - 1))
        if len(c) > 20:
            out[k] = max(0.0, float((c ** 2).mean() - (j[f"s_{outcome}"] + j[f"s_{outcome}_was"])[n > 5].mean()))
    return out


def covariance(weeks: int, comes: float, drift: float, carry: float) -> np.ndarray:
    i = np.arange(1, weeks + 1)
    return comes * carry ** np.abs(i[:, None] - i[None, :]) + drift * np.minimum(i[:, None], i[None, :])


def fit_weeks(v: dict[int, float], carry: float) -> tuple[float, float]:
    """The weekly noise that comes and goes, and the weekly drift, that fit the month-to-month spreads best."""
    x, y = [], []
    for k, var in v.items():
        n = WEEKS * (k + 1)
        c = np.zeros(n)
        c[:WEEKS], c[-WEEKS:] = -1 / WEEKS, 1 / WEEKS
        x.append([c @ covariance(n, 1, 0, carry) @ c, c @ covariance(n, 0, 1, carry) @ c])
        y.append(var)
    x, y = np.array(x), np.array(y)
    b = np.linalg.lstsq(x, y, rcond=None)[0]
    if b[1] < 0:
        b = np.array([float(x[:, 0] @ y / (x[:, 0] @ x[:, 0])), 0.0])
    if b[0] < 0:
        b = np.array([0.0, float(x[:, 1] @ y / (x[:, 1] @ x[:, 1]))])
    return float(b[0]), float(b[1])


def split_variance(weeks: int, comes: float, drift: float, carry: float) -> float:
    """Variance of one route's change from the weeks before to as many weeks during."""
    c = np.repeat([-1 / weeks, 1 / weeks], weeks)
    return float(c @ covariance(2 * weeks, comes, drift, carry) @ c)


def switch_variance(weeks: int, comes: float, drift: float, carry: float) -> float:
    """Variance of one route's average with the change on less its average with it off, week about."""
    c = np.where(np.arange(weeks) % 2 == 0, 2 / weeks, -2 / weeks)
    return float(c @ covariance(weeks, comes, drift, carry) @ c)


def routes_needed(design: str, weeks: int, effect: float, comes: float, drift: float, carry: float) -> int:
    """Routes in the whole test, an even number. `effect` is the change to find, as a log."""
    v = 4 * split_variance(weeks, comes, drift, carry) if design == "split" else switch_variance(weeks, comes, drift, carry)
    return max(2, int(2 * np.ceil(v * (NEED / effect) ** 2 / 2 - 1e-9)))


def smallest(design: str, routes: int, weeks: int, comes: float, drift: float, carry: float) -> float:
    """The smallest change that many routes and weeks would find 80% of the time."""
    v = 4 * split_variance(weeks, comes, drift, carry) if design == "split" else switch_variance(weeks, comes, drift, carry)
    return float(NEED * np.sqrt(v / routes))
