"""The models that turn the inputs into a forecast, and the month-by-month test (docs/plan.md, section 7)."""
from __future__ import annotations

import warnings
from dataclasses import dataclass

import lightgbm as lgb
import numpy as np
import pandas as pd

from . import ahead as A
from .tables import WINDOWS

SEED = 20261228
TREES = dict(objective="l1", learning_rate=0.03, num_leaves=7, min_data_in_leaf=400, feature_fraction=0.6, bagging_fraction=0.7, bagging_freq=1,
             lambda_l2=20.0, verbosity=-1, num_threads=6, seed=SEED, deterministic=True, force_row_wise=True)
ROUNDS = 200
RIDGE = 300.0                                       # pull of each regression weight toward zero, in groups' worth of data
FIRST_TARGET = 202508                               # the first month with a month before it
METHODS = ("last_month", "moved", "steady", "airline_part", "regression", "trees", "blend")
JUMP = 0.6                                          # a route that moved more than this in logs is counted as having moved this much, in fitting only


@dataclass
class Month:
    """One month's inputs, with the answers once they are public."""
    x: pd.DataFrame
    terms: pd.DataFrame                             # the airline's move, in pieces
    y: pd.Series | None = None                      # actual log fare
    n: pd.Series | None = None                      # actual passengers

    @property
    def month(self) -> int:
        return int(self.x.month.iloc[0])

    @property
    def seen(self) -> pd.Series:
        return (self.n >= A.MIN_MATCH) & self.y.notna()


def prepare(known: A.Known, month: int, least: int = A.MIN_LAST) -> Month:
    """The inputs to month's forecast. `known` may hold later months, and they are cut off here."""
    k = known.before(month)
    x = A.inputs(k, month, A.wander(k), least)
    return Month(x, A.airline_terms(k, month, pd.Index(sorted(x.series.unique()))))


def with_answers(m: Month, known: A.Known) -> Month:
    keys = pd.MultiIndex.from_frame(m.x[A.KEY])
    actual = known.fares[known.fares.month == m.month].set_index(A.KEY)
    return Month(m.x, m.terms, pd.Series(np.log(actual.fare.reindex(keys).to_numpy(float))), pd.Series(actual.pax.reindex(keys).fillna(0).to_numpy(float)))


def centered(v, by, weight):
    """Values less their weighted average inside each set."""
    return v - (v * weight).groupby(by).transform("sum") / weight.groupby(by).transform("sum")


def _moved(m: Month) -> pd.DataFrame:
    """Each airline and window's actual move in a past month, next to the terms that would have forecast it."""
    d = pd.DataFrame({"s": m.x.series, "z": m.y - m.x["last"], "n": m.n})[m.seen]
    return m.terms.assign(actual=A._mean(d.z, d.n, d.s), weight=d.groupby("s").n.sum()).dropna()


class Linear:
    """Ridge regression on the steady inputs, with a slope for everyone and a smaller one of its own for each window."""

    def __init__(self, x: pd.DataFrame, z: pd.Series, by: pd.Series, n: pd.Series, w: pd.Series):
        self.cols = list(A.STEADY)
        f = self._filled(x)
        f = f.apply(lambda c: centered(c, by, n))
        self.scale = f.std().replace(0, 1)
        X, W = self._design(f, x.win), w.to_numpy()[:, None]
        self.beta = np.linalg.solve((X * W).T @ X + RIDGE * np.eye(X.shape[1]), (X * W).T @ z.to_numpy())

    def _filled(self, x):
        f = x[self.cols].astype(float)
        return f.fillna(f.mean()).fillna(0.0)

    def _design(self, f, win):
        z = (f / self.scale).clip(-4, 4).to_numpy()
        return np.hstack([z] + [z * (win == w).to_numpy(float)[:, None] for w in WINDOWS])

    def __call__(self, x: pd.DataFrame, by: pd.Series, n: pd.Series) -> pd.Series:
        return pd.Series(self._design(self._filled(x).apply(lambda c: centered(c, by, n)), x.win) @ self.beta, x.index)


class Trees:
    """Gradient boosting on the same inputs."""

    def __init__(self, x, z, by, n, w):
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            self.fit = lgb.train(TREES, lgb.Dataset(x[self.cols()].astype(float), z.to_numpy(), weight=w.to_numpy()), num_boost_round=ROUNDS)

    @staticmethod
    def cols():
        return [*A.STEADY, "win_code"]

    def __call__(self, x, by, n):
        return centered(pd.Series(self.fit.predict(x[self.cols()].astype(float), num_threads=6), x.index), by, n)


def unexplained(m: Month, own: pd.Series) -> pd.DataFrame:
    """What each route, and each group on it, did in a past month that `own` does not explain.

    Both are pulled toward zero by how much sampling noise is in them.
    """
    d = m.x[A.KEY].assign(z=centered((m.y - m.x["last"])[m.seen], m.x.series[m.seen], m.n[m.seen]) - own[m.seen], n=m.n)[m.seen]
    d["z"] = d.z.clip(-JUMP, JUMP)
    v = m.x.noise[m.seen] ** 2 * (1 + m.x.n_last[m.seen] / d.n)
    split = max(float(np.average(d.z ** 2 - v, weights=d.n)), 1e-4) / 2             # half to the route, half to the group on it
    d["p"] = 1 / (split + v)
    g = d.assign(zp=d.z * d.p).groupby(["a", "b"])[["zp", "p"]].transform("sum")
    d["route"] = g.zp / (g.p + 1 / split)
    d["group"] = (d.z - d.route) * split / (split + v)
    return d.set_index(A.KEY)[["route", "group", "z"]]


def own_part(model, history: list[Month], now: Month) -> pd.Series:
    """The route's own part from one kind of model, plus a share of what the route did a year earlier that the model can't explain."""
    rows = []
    for m in history:
        x, n = m.x[m.seen], m.n[m.seen]
        z = centered((m.y - m.x["last"])[m.seen], x.series, n).clip(-JUMP, JUMP)
        rows.append(pd.DataFrame({"z": z, "n": n, "w": n / n.sum() * len(n), "by": x.series + f"|{m.month}"}).join(x[[*dict.fromkeys([*A.STEADY, "win_code", "win"])]]))
    h = pd.concat(rows, ignore_index=True)
    fit = model(h, h.z, h.by, h.n, h.w)
    size = now.x.n_last.astype(float)
    seasonal = bool(now.terms.seasonal.iloc[0])
    out = fit(now.x, now.x.series if seasonal else now.x.win, size)
    if not seasonal:
        return out
    left = {m.month: unexplained(m, fit(m.x, m.x.series, m.n.clip(lower=1e-9))) for m in history}
    share, months = np.array([A.START_PAST, A.START_PAST]), 0
    for t in sorted(left):
        ago = A.shift(t, -12)
        if ago in left:                                          # a month that shows how much of a year-earlier surprise came back
            j = left[t][["z"]].join(left[ago][["route", "group"]], how="inner")
            X = j[["route", "group"]].to_numpy()
            est = np.clip(np.linalg.lstsq(X, j.z.to_numpy(), rcond=None)[0], 0, 1)
            share, months = (share * (months + 1) + est) / (months + 2), months + 1
    ago = left.get(A.shift(now.month, -12))
    if ago is not None:
        j = ago.reindex(pd.MultiIndex.from_frame(now.x[A.KEY])).fillna(0.0).reset_index(drop=True)
        out = out + share[0] * j.route.set_axis(out.index) + share[1] * j.group.set_axis(out.index)
    return out


def fit_and_forecast(history: list[Month], now: Month) -> pd.DataFrame:
    """Every method's forecast of now's log fares, learned from the months in `history` and nothing else."""
    x, out = now.x, pd.DataFrame(index=now.x.index)
    seasonal = bool(now.terms.seasonal.iloc[0])
    out["last_month"] = x["last"]
    out["moved"] = x["last"] + x.series.map(now.terms.past).astype(float) if seasonal else np.nan
    out["steady"] = x["level"]
    w = A.learn_weights([_moved(m) for m in history])
    airline = now.terms.nation + now.terms[list(A.TERMS)] @ w
    out["airline_part"] = x["last"] + x.series.map(airline).astype(float)
    if history:
        out["regression"] = out.airline_part + own_part(Linear, history, now)
        out["trees"] = out.airline_part + own_part(Trees, history, now)
    else:
        out["regression"] = out["trees"] = out.airline_part
    out["blend"] = (out.regression + out.trees) / 2
    out.attrs["weights"] = dict(zip(A.TERMS, map(float, w)))
    return out


def walk(known: A.Known, months: list[int], first: int = FIRST_TARGET) -> pd.DataFrame:
    """Forecast each month from the ones before it. One row per group and month, with every method and the actual fare."""
    ready: dict[int, Month] = {}
    out, weights = [], {}
    for month in months:
        t = first
        while t < month:
            if t not in ready:
                ready[t] = with_answers(prepare(known, t), known.before(A.shift(t, 1)))
            t = A.shift(t, 1)
        now = prepare(known, month)
        f = fit_and_forecast([ready[t] for t in sorted(ready) if t < month], now)
        weights[month] = f.attrs["weights"]
        done = with_answers(now, known)
        out.append(now.x[["month", *A.KEY, "n_last", "noise"]].join(np.exp(f.astype(float))).assign(actual=np.exp(done.y), pax=done.n))
    d = pd.concat(out, ignore_index=True)
    d.attrs["weights"] = weights
    return d


def with_weights(known: A.Known, months: list[int], airline: float, past: float) -> pd.DataFrame:
    """The same test with other starting values for the two weights that only matter once there is a year-earlier month."""
    kept = A.START_AIRLINE, A.START_PAST
    A.START_AIRLINE, A.START_PAST = airline, past
    try:
        return walk(known, months)
    finally:
        A.START_AIRLINE, A.START_PAST = kept


def miss(d: pd.DataFrame, method: str) -> float:
    """The plan's score: the average miss as a share of the actual fare, weighted by passengers."""
    d = d[(d.pax >= A.MIN_GRADE) & d[method].notna()]
    return float(np.average((d[method] / d.actual - 1).abs(), weights=d.pax)) if len(d) else float("nan")


def table(d: pd.DataFrame, methods=METHODS) -> pd.DataFrame:
    return pd.DataFrame({m: {k: miss(g, k) for k in methods} | {"groups": int((g.pax >= A.MIN_GRADE).sum())} for m, g in d.groupby("month")}).T
