"""What a fare looks like next to similar routes (docs/plan.md, section 8 and amendments 11 to 14).

Every fare is predicted by a model that was fit without that route. The gap between the two is a reason to look,
and not a verdict: the file has no day of travel, time of day or seats left.
"""
from __future__ import annotations

import warnings
from concurrent.futures import ProcessPoolExecutor

import lightgbm as lgb
import numpy as np
import pandas as pd

from . import ahead as A
from . import tables

LOW_COST = {"WN", "F9", "NK", "G4", "MX", "SY", "XP", "B6"}
FOLDS, SEED, DRAWS = 10, 20261228, 2000
THE_MODEL = "trees"                              # named from July to December 2025, before any month of 2026 was scored
ON_ROUTE = 100                                      # sampled passengers in a month, for an airline to count as flying a route
CHOOSE = [202507 + i for i in range(6)]
SCORE = [202601 + i for i in range(9)]
REVIEW = [202607, 202608, 202609]
LISTED, LEAST, ENOUGH_ROUTES = 25, 200, 50
SAMPLE = 2.5                                        # one ticket in the file stands for 2.5
TRAITS = ("miles", "airlines", "metro_airlines", "low_cost_rival", "seats", "flights", "plane", "big_airport", "small_airport",
          "share_high", "share_low", "visitors_high", "visitors_low", "ahead_high", "ahead_low")
METHODS = ("curve", "regression", "trees")
TREES = dict(objective="l1", learning_rate=0.05, num_leaves=31, min_data_in_leaf=100, feature_fraction=0.7, bagging_fraction=0.7, bagging_freq=1, lambda_l2=10.0,
             verbosity=-1, num_threads=4, seed=SEED, deterministic=True, force_row_wise=True)
ROUNDS = 500


def one_code(t100: pd.DataFrame) -> pd.DataFrame:
    """T-100 with a renamed airport under one code, like the clean fares."""
    d = t100.assign(a=t100.a.replace(tables.SAME_AIRPORT), b=t100.b.replace(tables.SAME_AIRPORT))
    d = d.assign(a=d[["a", "b"]].min(axis=1), b=d[["a", "b"]].max(axis=1))
    return d.groupby(["month", "a", "b"], as_index=False).agg(flights=("flights", "sum"), seats=("seats", "sum"), flown=("flown", "sum"), miles=("miles", "max"))


def _ends(d: pd.DataFrame, *values: str) -> pd.DataFrame:
    """One row for each end of a route: the airport, the route and the values."""
    keep = ["month", "a", "b", *values]
    return pd.concat([d[keep].assign(p=d.a), d[keep].assign(p=d.b)], ignore_index=True)


def traits(fares: pd.DataFrame, flows: pd.DataFrame, t100: pd.DataFrame, cities: pd.Series) -> pd.DataFrame:
    """One row for each airline, route and month, with everything the models may use. No fare goes into it."""
    fares = fares[fares.a != fares.b]                                                                         # a few tickets go nowhere
    n = fares.groupby(["month", "airline", "a", "b"], as_index=False).agg(pax=("pax", "sum"))
    far = pd.concat([fares[["a", "b", "miles"]].astype({"miles": float}), t100[["a", "b", "miles"]]]).groupby(["a", "b"]).miles
    far = far.median().where(lambda v: v > 0).rename("miles")                                                # the file leaves some distances out
    n = n.merge(far.reset_index(), on=["a", "b"], how="left")
    on = n[n.pax >= ON_ROUTE]
    route = on.groupby(["month", "a", "b"]).agg(airlines=("airline", "nunique"), low=("airline", lambda s: s.isin(LOW_COST).sum())).reset_index()
    city = lambda s: s.map(cities).fillna(-1).astype(int)                                                      # noqa: E731
    on = on.assign(c1=np.minimum(city(on.a), city(on.b)), c2=np.maximum(city(on.a), city(on.b)))
    metro = on.groupby(["month", "c1", "c2"]).airline.nunique().rename("metro_airlines").reset_index()
    d = n.merge(route, on=["month", "a", "b"], how="left").assign(c1=np.minimum(city(n.a), city(n.b)), c2=np.maximum(city(n.a), city(n.b)))
    d = d.merge(metro, on=["month", "c1", "c2"], how="left")
    d["airlines"], d["metro_airlines"] = d.airlines.fillna(1).clip(lower=1), d.metro_airlines.fillna(1).clip(lower=1)
    d["low_cost_rival"] = (d.low.fillna(0) - (d.airline.isin(LOW_COST) & (d.pax >= ON_ROUTE)) > 0).astype(float)
    d = d.merge(t100[["month", "a", "b", "seats", "flights"]], on=["month", "a", "b"], how="left")
    d["plane"] = d.seats / d.flights

    size = _ends(t100, "seats").groupby(["month", "p"]).seats.sum()
    here = _ends(n, "pax").groupby(["month", "p"]).pax.sum()
    mine = pd.concat([n.assign(p=n.a), n.assign(p=n.b)]).groupby(["month", "airline", "p"]).pax.sum()

    flows = flows[flows.origin != flows.dest]
    f = flows.assign(a=flows[["origin", "dest"]].min(axis=1), b=flows[["origin", "dest"]].max(axis=1))
    trips = f[~f.one_way]
    at = pd.concat([trips.assign(p=trips.dest, visit=trips.pax), trips.assign(p=trips.origin, visit=0)])     # a round trip is a visit at its far end
    at = at.groupby(["month", "p", "a", "b"], as_index=False).agg(visit=("visit", "sum"), trips=("pax", "sum"))
    early = f.assign(ahead=f.pax.where(f.win != "21AP", 0)).groupby(["month", "a", "b"], as_index=False).agg(ahead=("ahead", "sum"), sold=("pax", "sum"))
    early = _ends(early, "ahead", "sold")
    end = early.merge(at, on=["month", "p", "a", "b"], how="left").fillna({"visit": 0, "trips": 0})
    whole = end.groupby(["month", "p"])[["ahead", "sold", "visit", "trips"]].transform("sum")
    rest = whole - end[["ahead", "sold", "visit", "trips"]]                                                   # the airport without this route
    end["visitors"], end["ahead_share"] = rest.visit / rest.trips.where(rest.trips > 0), rest.ahead / rest.sold.where(rest.sold > 0)
    end = end.set_index(["month", "p", "a", "b"])[["visitors", "ahead_share"]]

    def look(s, *cols):
        return s.reindex(pd.MultiIndex.from_frame(d[list(cols)])).to_numpy(float)

    ends = {"airport": [look(size, "month", p) for p in ("a", "b")], "share": [look(mine, "month", "airline", p) / look(here, "month", p) for p in ("a", "b")],
            "visitors": [look(end.visitors, "month", p, "a", "b") for p in ("a", "b")], "ahead": [look(end.ahead_share, "month", p, "a", "b") for p in ("a", "b")]}
    for name, (x, y) in ends.items():
        high, low = np.fmax(x, y), np.fmin(x, y)
        d["big_airport" if name == "airport" else f"{name}_high"], d["small_airport" if name == "airport" else f"{name}_low"] = high, low
    return d[["month", "airline", "a", "b", *TRAITS]]


def frame(fares: pd.DataFrame, x: pd.DataFrame, least: int = A.MIN_GRADE) -> pd.DataFrame:
    """The groups to predict, with their traits, log fare and fold. Airlines with too few routes to compare are left out."""
    d = fares[(fares.pax >= least) & (fares.a != fares.b)].drop(columns=["miles"]).merge(x, on=["month", "airline", "a", "b"], how="left")
    many = d.groupby("airline").apply(lambda g: len(g[["a", "b"]].drop_duplicates()), include_groups=False)
    d = d[d.airline.isin(many[many >= ENOUGH_ROUTES].index)].reset_index(drop=True)
    pairs = d[["a", "b"]].drop_duplicates().sort_values(["a", "b"], ignore_index=True)
    pairs["fold"] = np.random.default_rng(SEED).permutation(len(pairs)) % FOLDS
    return d.merge(pairs, on=["a", "b"], how="left").assign(y=lambda q: np.log(q.fare), w=lambda q: np.minimum(q.pax, 2000.0))


def _bend(d: pd.DataFrame) -> np.ndarray:
    far = np.log(d.miles.to_numpy(float)) - 6.7
    return np.column_stack([np.ones(len(d)), far, far ** 2])


def _curve(fit: pd.DataFrame, now: pd.DataFrame) -> np.ndarray:
    """Log fare against distance, a bent line for each airline, window and month."""
    pull = np.diag([1e-6, 200.0, 200.0])                                           # keeps a thin airline's line from swinging
    out, X, Z = np.full(len(now), np.nan), _bend(fit), _bend(now)
    y, w = fit.y.to_numpy(), fit.w.to_numpy()
    rows = fit.groupby(["airline", "win", "month"]).indices
    for k, here in now.groupby(["airline", "win", "month"]).indices.items():
        r = rows.get(k)
        if r is None or len(r) < 5:                                                # too few routes that month: every month of that airline and window
            r = np.concatenate([v for q, v in rows.items() if q[:2] == k[:2]])
        x = X[r]
        out[here] = Z[here] @ np.linalg.solve((x * w[r, None]).T @ x + pull, (x * w[r, None]).T @ y[r])
    return out


def _numbers(d: pd.DataFrame) -> pd.DataFrame:
    z = d[list(TRAITS)].astype(float).copy()
    for c in ("miles", "seats", "flights", "plane", "big_airport", "small_airport", "airlines", "metro_airlines"):
        z[c] = np.log(z[c].clip(lower=1))
    z["miles2"] = (z.miles - 6.7) ** 2
    return z


def _regression(fit: pd.DataFrame, now: pd.DataFrame, pull: float = 50.0) -> np.ndarray:
    """A level for each airline and window and for each month and window, and a slope for each trait that may differ by window and by airline."""
    f, n = _numbers(fit), _numbers(now)
    mid, scale = f.mean(), f.std().replace(0, 1)
    f, n = ((q.fillna(mid) - mid) / scale for q in (f, n))
    levels = [sorted(fit.airline.unique()), sorted(fit.win.unique()), sorted(fit.month.unique())]

    def design(z, d):
        air = np.column_stack([(d.airline == a).to_numpy(float) for a in levels[0]])
        win = np.column_stack([(d.win == a).to_numpy(float) for a in levels[1]])
        mon = np.column_stack([(d.month == a).to_numpy(float) for a in levels[2]])
        v = z.to_numpy()
        cross = lambda p, q: (p[:, :, None] * q[:, None, :]).reshape(len(p), -1)                                # noqa: E731
        return np.hstack([np.ones((len(d), 1)), cross(air, win), cross(mon, win), cross(mon, air), v, cross(win, v), cross(air, v)])

    w, y = fit.w.to_numpy() / fit.w.mean(), fit.y.to_numpy()
    left, right = 0.0, 0.0
    for at in np.array_split(np.arange(len(fit)), max(len(fit) // 20000, 1)):       # in pieces, to stay small in memory
        X = design(f.iloc[at], fit.iloc[at])
        left, right = left + (X * w[at, None]).T @ X, right + (X * w[at, None]).T @ y[at]
    keep = np.full(len(left), pull)
    keep[0] = 1e-6
    beta = np.linalg.solve(left + np.diag(keep), right)
    return np.concatenate([design(n.iloc[at], now.iloc[at]) @ beta for at in np.array_split(np.arange(len(now)), max(len(now) // 20000, 1))])


def _trees(fit: pd.DataFrame, now: pd.DataFrame) -> np.ndarray:
    names = sorted(fit.airline.unique())
    x = lambda d: _numbers(d).assign(airline=pd.Categorical(d.airline, names).codes, win=pd.Categorical(d.win, tables.WINDOWS).codes,       # noqa: E731
                                     t=(d.month // 100 - 2025) * 12 + d.month % 100, season=d.month % 100)
    start_fit, start_now = _curve(fit, fit), _curve(fit, now)                      # the trees learn what distance leaves over
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        m = lgb.train(TREES, lgb.Dataset(x(fit), fit.y.to_numpy() - start_fit, weight=fit.w.to_numpy(), categorical_feature=["airline"]), num_boost_round=ROUNDS)
    return start_now + m.predict(x(now), num_threads=4)


def _fold(d: pd.DataFrame, k: int) -> pd.DataFrame:
    fit, now = d[d.fold != k], d[d.fold == k]
    return pd.DataFrame({name: np.exp(f(fit, now)) for name, f in (("curve", _curve), ("regression", _regression), ("trees", _trees))}, index=now.index)


def predict(d: pd.DataFrame) -> pd.DataFrame:
    """Every group's normal fare by each method, from models that never saw its route."""
    with ProcessPoolExecutor(2) as pool:
        parts = list(pool.map(_fold, [d] * FOLDS, range(FOLDS)))
    return d.join(pd.concat(parts))


def miss(d: pd.DataFrame, method: str) -> float:
    return float(np.average((d[method] / d.fare - 1).abs(), weights=d.pax))


def choose(d: pd.DataFrame) -> str:
    early = d[d.month.isin(CHOOSE)]
    return min(("regression", "trees"), key=lambda m: miss(early, m))


def compare(d: pd.DataFrame, method: str, rule: str = "curve", draws: int = DRAWS) -> dict:
    """The method's miss less the rule's over the scoring months, with a 95% interval from redrawing whole routes."""
    d = d[d.month.isin(SCORE)]
    e = pd.DataFrame({"r": d.a + d.b, "w": d.pax, "m": (d[method] / d.fare - 1).abs() * d.pax, "c": (d[rule] / d.fare - 1).abs() * d.pax})
    t = e.groupby("r")[["w", "m", "c"]].sum().to_numpy()
    rng, gaps = np.random.default_rng(SEED), []
    for _ in range(draws):
        s = t[rng.integers(0, len(t), len(t))].sum(axis=0)
        gaps.append((s[1] - s[2]) / s[0])
    low, high = np.quantile(gaps, [0.025, 0.975])
    return {"miss": miss(d, method), "rule_miss": miss(d, rule), "gap": miss(d, method) - miss(d, rule), "low": float(low), "high": float(high), "routes": len(t), "groups": len(d), "better": bool(high < 0)}


def gaps(d: pd.DataFrame, method: str, months: list[int]) -> pd.DataFrame:
    """What each route's passengers paid over these months next to what the normal fares would have come to."""
    q = d[d.month.isin(months)].assign(paid=lambda z: z.pax * z.fare, normal=lambda z: z.pax * z[method])
    out = q.groupby(["airline", "a", "b"]).agg(pax=("pax", "sum"), paid=("paid", "sum"), normal=("normal", "sum"), miles=("miles", "max"), airlines=("airlines", "median"))
    out["gap"] = out.paid / out.normal - 1
    w = q.groupby(["airline", "a", "b", "win"])[["paid", "normal"]].sum()
    return out.join((w.paid / w.normal - 1).unstack("win").add_prefix("gap_"))


def review(d: pd.DataFrame, method: str) -> pd.DataFrame:
    """The review list: for each airline, the routes furthest from normal in either direction."""
    now = gaps(d, method, REVIEW)
    now = now[now.pax >= LEAST]
    ago = gaps(d, method, [m - 100 for m in REVIEW])
    now["gap_year_ago"] = ago.gap.where(ago.pax >= LEAST).reindex(now.index)
    many = now.groupby("airline").size()
    now = now[now.index.get_level_values("airline").isin(many[many >= ENOUGH_ROUTES].index)]
    now["passengers"], now["dollars"] = now.pax * SAMPLE, (now.paid - now.normal) * SAMPLE
    now["fare"], now["normal_fare"] = now.paid / now.pax, now.normal / now.pax
    now["rank"] = np.log1p(now.gap).abs().groupby("airline").rank(ascending=False, method="first").astype(int)
    return now.reset_index().sort_values(["airline", "rank"], ignore_index=True)
