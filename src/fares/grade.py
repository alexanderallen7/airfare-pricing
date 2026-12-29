"""Scores, ranges, the decision rule and the miss nobody can avoid (docs/plan.md, section 7)."""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import stats

from . import ahead as A
from .models import miss

DRAWS = 2000
SEED = 20261228
THE_MODEL = "regression"                            # named from the building months, before any test month was scored
SIZES = (0, 200, 500, 1500, np.inf)                 # passengers last month, for the ranges
HOLDS = 0.80


def graded(d: pd.DataFrame) -> pd.DataFrame:
    return d[(d.pax >= A.MIN_GRADE) & d.actual.notna()]


def compare(d: pd.DataFrame, method: str, rule: str, draws: int = DRAWS, seed: int = SEED) -> dict:
    """The method's miss less the rule's, with a 95% interval. An airline's month is drawn whole or not at all."""
    d = graded(d)
    d = d[d[method].notna() & d[rule].notna()]
    e = pd.DataFrame({"c": d.airline + d.month.astype(str), "w": d.pax, "m": (d[method] / d.actual - 1).abs() * d.pax, "r": (d[rule] / d.actual - 1).abs() * d.pax})
    t = e.groupby("c")[["w", "m", "r"]].sum().to_numpy()
    pick = np.random.default_rng(seed).integers(0, len(t), (draws, len(t)))
    s = t[pick].sum(axis=1)
    gap = (s[:, 1] - s[:, 2]) / s[:, 0]
    low, high = np.quantile(gap, [0.025, 0.975])
    return {"method": method, "rule": rule, "miss": miss(d, method), "rule_miss": miss(d, rule), "gap": miss(d, method) - miss(d, rule), "low": float(low), "high": float(high),
            "groups": len(d), "airline_months": len(t), "months": int(d.month.nunique()), "better": bool(high < 0)}


def decide(d: pd.DataFrame, method: str = THE_MODEL) -> dict:
    """The rule fixed in the plan. The model has to beat both simple rules, each over every test month where it exists."""
    second = d[d.moved.notna()]
    both = d.assign(moved=d.moved.fillna(d.last_month))
    first, then, check = compare(d, method, "last_month"), compare(second, method, "moved"), compare(both, method, "moved")
    adds = first["better"] and then["better"]
    simple = min(("last_month", "moved"), key=lambda r: miss(second, r))
    return {"last_month": first, "moved": then, "check": check, "adds": adds, "publish": method if adds else simple}


def by_month(d: pd.DataFrame, method: str, rule: str) -> dict:
    """The method's lead over the rule with each month as one observation, every month counting the same. Airlines move
    together, so this is a stricter interval than `compare` gives. It's from Student's t."""
    d = d[d[rule].notna()]
    x = np.array([miss(g, rule) - miss(g, method) for _, g in d.groupby("month")])
    reach = float(stats.t.ppf(0.975, len(x) - 1) * x.std(ddof=1) / np.sqrt(len(x)))
    return {"lead": float(x.mean()), "low": float(x.mean() - reach), "high": float(x.mean() + reach), "each": dict(zip(sorted(d.month.unique()), map(float, x)))}


def _bucket(d: pd.DataFrame) -> pd.Series:
    return d.win.astype(str) + "|" + pd.cut(d.n_last, SIZES, right=False, labels=False).astype(str)


def ranges(past: pd.DataFrame, now: pd.DataFrame, method: str) -> pd.DataFrame:
    """Low and high for each forecast, from how far the same method missed in earlier months on groups like it.

    The range is the same distance up and down in logs: the distance that 80% of those earlier misses stayed inside.
    """
    p = graded(past)
    p = p[p[method].notna()]
    far = np.log(p[method] / p.actual).abs()
    wide = far.groupby(_bucket(p)).quantile(HOLDS)
    reach = _bucket(now).map(wide).fillna(float(far.quantile(HOLDS)))
    return pd.DataFrame({"low": now[method] * np.exp(-reach), "high": now[method] * np.exp(reach)}, index=now.index)


def held(d: pd.DataFrame, method: str, months: list[int]) -> pd.DataFrame:
    """How often each month's ranges held, made from the months before it."""
    out = []
    for m in months:
        now = d[d.month == m]
        r = ranges(d[d.month < m], now, method)
        g = graded(now.join(r))
        g = g[g[method].notna()]
        inside = (g.actual >= g.low) & (g.actual <= g.high)
        out.append({"month": m, "held": inside.mean(), "held_by_passenger": np.average(inside, weights=g.pax), "half_width": float((np.log(g.high / g[method])).median()), "groups": len(g)})
    return pd.DataFrame(out).set_index("month")


def unavoidable(d: pd.DataFrame, known: A.Known) -> float:
    """The miss a perfect forecast of the true average would still have, because the published fare is itself an
    average over a sample. For a bell-shaped error that is 0.8 of its standard deviation."""
    v = pd.concat([A.noise(known)[m].rename("v").reset_index().assign(month=m) for m in sorted(d.month.unique())], ignore_index=True)
    g = graded(d).merge(v, on=["month", *A.KEY], how="left")
    return float(np.average(np.sqrt(2 / np.pi) * np.sqrt(g.v), weights=g.pax))


def other_scores(d: pd.DataFrame, method: str) -> dict:
    g = graded(d)
    g = g[g[method].notna()]
    e = g[method] / g.actual - 1
    return {"miss": miss(d, method), "dollars": float(np.average((g[method] - g.actual).abs(), weights=g.pax)), "within10": float(np.average(e.abs() <= 0.10, weights=g.pax)),
            "signed": float(np.average(e, weights=g.pax)), "log_miss": float(np.average(np.log(g[method] / g.actual).abs(), weights=g.pax)), "groups": len(g), "passengers": int(g.pax.sum())}
