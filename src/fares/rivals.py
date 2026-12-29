"""What other airlines' fares did when a rival came or went, and after Spirit stopped flying (docs/plan.md, section 11
and amendment 26).

The routes that changed are compared with routes that did not, in the same months. A fit on the unchanged routes says
what each airline's fare would have done given its distance, visitors and size, and the rest is the difference shown.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from . import tables
from .demand import shift

ON, LEAST, DRAWS, SEED = 100, 50, 500, 20261228
BEFORE, AFTER = (-3, -2, -1), (0, 1, 2)
EVENTS = [202510 + i for i in range(3)] + [202601 + i for i in range(7)]
SPIRIT = "NK"
SUMMER_25, SUMMER_26, WINTER = [202507, 202508, 202509], [202607, 202608, 202609], [202510, 202511, 202512, 202601, 202602, 202603]
LAST_MONTHS = [202601, 202602, 202603]
EARLY = ("2290", "91UP")
TRAITS = ("miles", "visitors_high", "visitors_low")


def on_route(fares: pd.DataFrame) -> pd.DataFrame:
    """Whether each airline is on each route in each month: rows of airline and route, a column for each month."""
    f = fares[fares.a != fares.b]
    return f.groupby(["month", "airline", "a", "b"]).pax.sum().unstack("month", fill_value=0) >= ON


def city_pairs(routes: pd.DataFrame, cities: pd.Series) -> pd.Series:
    x, y = routes.a.map(cities).fillna(-1).astype(int), routes.b.map(cities).fillna(-2).astype(int)
    return np.minimum(x, y).astype(str) + "-" + np.maximum(x, y).astype(str)


def find_events(on: pd.DataFrame) -> pd.DataFrame:
    """Every entry and exit that holds for three months on both sides, at airlines other than Spirit."""
    out = []
    for g in EVENTS:
        before, after = on[[shift(g, k) for k in BEFORE]], on[[shift(g, k) for k in AFTER]]
        for kind, hit in (("entry", ~before.any(axis=1) & after.all(axis=1)), ("exit", before.all(axis=1) & ~after.any(axis=1))):
            out.append(on.index[hit].to_frame(index=False).assign(month=g, kind=kind))
    e = pd.concat(out, ignore_index=True)
    return e[e.airline != SPIRIT].reset_index(drop=True)


def seasonal(events: pd.DataFrame, flown: pd.DataFrame, sold: pd.DataFrame) -> np.ndarray:
    """Whether a change follows the season. An entry does if the airline, or the small-jet operators that fly the route for
    it, flew it in the same months a year earlier. An exit does if they did not."""
    ops = sold.groupby(["a", "b", "airline"]).operator.agg(set)
    there = flown[flown.seats > 0].assign(a=lambda d: d.a.replace(tables.SAME_AIRPORT), b=lambda d: d.b.replace(tables.SAME_AIRPORT))
    there = there.assign(x=there[["a", "b"]].min(axis=1), y=there[["a", "b"]].max(axis=1)).groupby(["month", "x", "y"]).operator.agg(set)
    out = []
    for e in events.itertuples():
        mine = ops.get((e.a, e.b, e.airline), set()) | {e.airline}
        flew = any(mine & there.get((shift(e.month, k) - 100, e.a, e.b), set()) for k in AFTER)
        out.append(flew == (e.kind == "entry"))
    return np.array(out)


def wide(fares: pd.DataFrame, value: str = "fare") -> pd.DataFrame:
    """Log fares by airline, route and window, a column for each month. A month with too few passengers is missing."""
    f = fares[(fares.a != fares.b) & (fares.pax >= LEAST)]
    return np.log(f.set_index(["airline", "a", "b", "win", "month"])[value]).unstack("month")


def _design(d: pd.DataFrame, airlines: list[str]) -> np.ndarray:
    far = np.log(d.miles.to_numpy(float))
    x = [np.ones(len(d)), far, far ** 2, d.visitors_high.to_numpy(float), d.visitors_low.to_numpy(float), np.log(d.pax.to_numpy(float))]
    return np.column_stack(x + [(d.airline == a).to_numpy(float) for a in airlines[1:]])


def beyond(treated: pd.DataFrame, control: pd.DataFrame, outcomes: list[str], w_t: np.ndarray | None = None, w_c: np.ndarray | None = None) -> np.ndarray:
    """What each changed row did beyond the fit on unchanged rows, one column for each outcome."""
    airlines = sorted(set(control.airline))
    x, y = _design(control, airlines), control[outcomes].to_numpy(float)
    w = np.ones(len(x)) if w_c is None else w_c
    g = (x * w[:, None]).T
    beta = np.linalg.solve(g @ x + 1e-8 * np.eye(x.shape[1]), g @ y)
    return treated[outcomes].to_numpy(float) - _design(treated, airlines) @ beta


def average(parts: list[tuple[pd.DataFrame, pd.DataFrame]], outcomes: list[str], draws: int = DRAWS, seed: int = SEED) -> dict[str, dict]:
    """Average difference over every cohort, weighted by passengers before, with intervals from redrawing whole routes.

    `parts` holds one pair for each cohort: rows that changed and rows that did not. A route keeps one weight in a redraw,
    whatever cohort, airline or window it shows up in.
    """
    parts = [(t[t.airline.isin(set(c.airline))], c) for t, c in parts]
    parts = [(t, c) for t, c in parts if len(t) and len(c) > 50]
    names = pd.Index(sorted({r for t, c in parts for d in (t, c) for r in d.route}))
    codes = [(names.get_indexer(t.route), names.get_indexer(c.route)) for t, c in parts]
    size = [t.pax.to_numpy(float) for t, _ in parts]
    point = np.zeros(len(outcomes))
    total = 0.0
    for (t, c), n in zip(parts, size):
        point += n @ beyond(t, c, outcomes)
        total += n.sum()
    rng, redraws = np.random.default_rng(seed), []
    fits = [(_design(c, sorted(set(c.airline))), c[outcomes].to_numpy(float), _design(t, sorted(set(c.airline))), t[outcomes].to_numpy(float)) for t, c in parts]
    for _ in range(draws):
        w = rng.exponential(1.0, len(names))                                                     # every route keeps some weight, so no airline drops out of a redraw
        up, down = np.zeros(len(outcomes)), 0.0
        for (xc, yc, xt, yt), (it, ic), n in zip(fits, codes, size):
            g = (xc * w[ic][:, None]).T
            left = yt - xt @ np.linalg.solve(g @ xc + 1e-8 * np.eye(xc.shape[1]), g @ yc)
            up += (n * w[it]) @ left
            down += (n * w[it]).sum()
        redraws.append(up / down)
    b = np.array(redraws)
    lo, hi = np.quantile(b, [0.025, 0.975], axis=0)
    routes = len(np.unique(np.concatenate([i for i, _ in codes])))
    return {o: {"b": float(point[i] / total), "low": float(lo[i]), "high": float(hi[i]), "rows": int(sum(len(t) for t, _ in parts)), "routes": routes,
                "compared_with": len(np.unique(np.concatenate([i for _, i in codes])))} for i, o in enumerate(outcomes)}


def base(fares: pd.DataFrame, months: list[int], traits: pd.DataFrame) -> pd.DataFrame:
    """Passengers and traits of each airline, route and window over some months."""
    f = fares[fares.month.isin(months) & (fares.a != fares.b)]
    p = f.groupby(["airline", "a", "b", "win"]).pax.sum()
    t = traits[traits.month.isin(months)].groupby(["airline", "a", "b"])[list(TRAITS)].mean()
    return p.reset_index().merge(t.reset_index(), on=["airline", "a", "b"], how="inner").dropna().assign(route=lambda d: d.a + d.b)


def cohorts(fares: pd.DataFrame, traits: pd.DataFrame, events: pd.DataFrame, on: pd.DataFrame, cities: pd.Series) -> dict[tuple[str, int], tuple[pd.DataFrame, pd.DataFrame]]:
    """For each kind of change and month: the other airlines' rows on changed routes, and rows on unchanged routes."""
    y = wide(fares)
    routes_on = on.groupby(["a", "b"])
    spirit = {(a, b) for (al, a, b), v in on.iterrows() if al == SPIRIT and v.any()}
    out = {}
    for g in EVENTS:
        span = [shift(g, k) for k in (*BEFORE, *AFTER)]
        now = on[span]
        steady = (now.all(axis=1) | ~now.any(axis=1)).groupby(["a", "b"]).all()
        steady = {r for r, v in steady.items() if v} - spirit
        here = events[(events.month == g)]
        changed = {(e.a, e.b) for e in here.itertuples()} - spirit
        near = set(city_pairs(pd.DataFrame(sorted(changed), columns=["a", "b"]), cities)) if changed else set()
        b = base(fares, [shift(g, k) for k in BEFORE], traits)
        d = b.join(y, on=["airline", "a", "b", "win"])
        d = d[d[span].notna().all(axis=1)]
        level = d[[shift(g, k) for k in BEFORE]].mean(axis=1)
        for k in range(-6, 6):
            m = shift(g, k)
            d[f"m{k}"] = d[m] - level if m in d else np.nan
        d["effect"] = d[[f"m{k}" for k in AFTER]].mean(axis=1)
        d["earlier"] = d[["m-6", "m-5", "m-4"]].mean(axis=1, skipna=False)
        key = list(zip(d.a, d.b))
        plain = d[[k in steady for k in key]]
        plain = plain[~city_pairs(plain, cities).isin(near)]
        for kind, e in here.groupby("kind"):
            who = {(x.a, x.b): x.airline for x in e.itertuples() if (x.a, x.b) not in spirit}
            other = {(x.a, x.b) for x in here.itertuples() if x.kind != kind}                       # one airline came and another left: neither
            t = d[[k in who and k not in other for k in key]]
            t = t[t.airline != pd.Series([who.get(k) for k in zip(t.a, t.b)], index=t.index)]
            if len(t):
                out[kind, g] = (t, plain)
    return out


def whole_routes(fares: pd.DataFrame, traits: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """The same tables with every airline on a route added together, Spirit included."""
    f = fares.assign(x=fares.fare * fares.pax).groupby(["month", "a", "b", "win"], as_index=False)[["x", "pax"]].sum()
    f = f.assign(airline="all", fare=f.x / f.pax, travelers=f.pax.astype(float))
    return f, traits.groupby(["month", "a", "b"], as_index=False)[list(TRAITS)].mean().assign(airline="all")


def spirit_rows(fares: pd.DataFrame, traits: pd.DataFrame, on: pd.DataFrame, cities: pd.Series, value: str = "fare") -> tuple[pd.DataFrame, pd.DataFrame]:
    """The other airlines' rows on the routes Spirit flew until the end, and rows on routes it never flew."""
    f = fares[fares.airline != SPIRIT]
    y = wide(f, value)
    nk = on.xs(SPIRIT, level="airline")
    left = {r for r, v in nk[SUMMER_25 + LAST_MONTHS].all(axis=1).items() if v}
    ever = {r for r, v in nk.any(axis=1).items() if v}
    linked = set(city_pairs(pd.DataFrame(sorted(ever), columns=["a", "b"]), cities))
    same = (on[SUMMER_25].all(axis=1) == on[SUMMER_26].all(axis=1)) & (on[SUMMER_25].any(axis=1) == on[SUMMER_26].any(axis=1))
    same = {r for r, v in same.groupby(["a", "b"]).all().items() if v}
    b = base(f, SUMMER_25, traits)
    d = b.join(y, on=["airline", "a", "b", "win"])
    for m, was in zip(SUMMER_26, SUMMER_25):
        d[f"y{m}"] = d[m] - d[was]
    d["effect"] = d[[f"y{m}" for m in SUMMER_26]].mean(axis=1, skipna=False)
    level = d[SUMMER_25].mean(axis=1, skipna=False)
    for m in WINTER:
        d[f"w{m}"] = d[m] - level
    d["earlier"] = d[[f"w{m}" for m in WINTER]].mean(axis=1, skipna=False)
    key = list(zip(d.a, d.b))
    treated, plain = d[[k in left for k in key]], d[[k in same and k not in ever for k in key]]
    return treated, plain[~city_pairs(plain, cities).isin(linked)]


def gap(parts_late, parts_early, outcome: str = "effect", draws: int = DRAWS) -> dict:
    """Late less early, with the same redraw of routes for both."""
    parts = [(t.assign(route=t.route), c) for t, c in parts_late], [(t, c) for t, c in parts_early]
    names = pd.Index(sorted({r for side in parts for t, c in side for d in (t, c) for r in d.route}))
    rng = np.random.default_rng(SEED)

    def one(side, w):
        up = down = 0.0
        for t, c in side:
            t = t[t.airline.isin(set(c.airline))]
            if not len(t) or len(c) <= 50:
                continue
            n = t.pax.to_numpy(float) * w[names.get_indexer(t.route)]
            up += float(n @ beyond(t, c, [outcome], None, w[names.get_indexer(c.route)])[:, 0])
            down += n.sum()
        return up / down

    point = one(parts[0], np.ones(len(names))) - one(parts[1], np.ones(len(names)))
    b = [(lambda w: one(parts[0], w) - one(parts[1], w))(rng.exponential(1.0, len(names))) for _ in range(draws)]
    lo, hi = np.quantile(b, [0.025, 0.975])
    return {"b": float(point), "low": float(lo), "high": float(hi)}
