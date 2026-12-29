"""How passengers respond to price (docs/plan.md, section 9 and amendment 23).

Prices and demand push on each other, so a plain regression of one on the other is only a comparison. The fuel
instrument moves fares on long routes more than on short ones for a reason that has nothing to do with who wants to fly.
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import stats

from . import config, tables

LEAST = 100
BOUGHT = {"21AP": (0, 1), "2290": (1, 2, 3), "91UP": (3, 4, 5, 6)}                   # months before travel whose fuel price counts
PUBLISHED = {"21AP": (-1.428, -0.595), "2290": (-1.743, -0.787), "91UP": (-1.743, -0.787)}   # Gillen, Morrison and Stewart, by window
STRONG = 10.0
WINDOW = {"21AP": "late", "2290": "middle", "91UP": "early"}


def shift(month: int, by: int) -> int:
    k = month // 100 * 12 + month % 100 - 1 + by
    return k // 12 * 100 + k % 12 + 1


SOLD_BY = """
    select RpYear::int * 100 + RpMonth::int as month, least({a}, {b}) as a, greatest({a}, {b}) as b, trim(OpCarrier_{i}) as operator, {mkt} as airline, count(*) as n
    from {source} where CouponSeg >= {i} and coalesce(trim(ViaApt_{i}), '') = '' group by all"""


def sold_by(releases=None) -> pd.DataFrame:
    """Which airline sold the seats each operator flew, by route and month: passengers in the first two flights of every ticket."""
    path = config.TABLES / "sold_by.parquet"
    releases = releases or tables.on_record()
    if path.exists() and set(pd.read_parquet(path, columns=["month"]).month) == set(releases):
        return pd.read_parquet(path)
    con = config.connect("4GB")
    source = "read_parquet([" + ",".join(f"'{r.path.as_posix()}'" for r in releases.values()) + "])"
    q = " union all ".join(SOLD_BY.format(source=source, i=i, a=tables._airport(f"Apt_{i}", True), b=tables._airport(f"Apt_{i + 1}", True), mkt=tables._airline(f"MktCarrier_{i}")) for i in (1, 2))
    d = con.execute(f"select month, a, b, operator, airline, sum(n)::int as n from ({q}) group by all").fetchdf()
    d.sort_values(["month", "a", "b", "operator", "airline"], ignore_index=True).to_parquet(path, index=False)
    return pd.read_parquet(path)


def seats_by_airline(flown: pd.DataFrame, sold: pd.DataFrame) -> pd.DataFrame:
    """Seats by the airline that sold them. An operator's seats are split by its passengers' airlines, or kept as its own if none were sampled."""
    f = flown.assign(a=flown.a.replace(tables.SAME_AIRPORT), b=flown.b.replace(tables.SAME_AIRPORT))
    f = f.assign(a=f[["a", "b"]].min(axis=1), b=f[["a", "b"]].max(axis=1)).groupby(["month", "a", "b", "operator"], as_index=False).seats.sum()
    s = sold.assign(share=sold.n / sold.groupby(["month", "a", "b", "operator"]).n.transform("sum"))
    d = f.merge(s[["month", "a", "b", "operator", "airline", "share"]], on=["month", "a", "b", "operator"], how="left")
    d["airline"] = d.airline.fillna(d.operator.replace(tables.SAME_AIRLINE))
    d["seats"] = d.seats * d.share.fillna(1.0)
    return d.groupby(["month", "a", "b", "airline"], as_index=False).seats.sum()


def fuel_paid(fuel: pd.Series, month: int, window: str) -> float:
    return float(np.mean([fuel[shift(month, -k)] for k in BOUGHT[window]]))


def changes(fares: pd.DataFrame, seats: pd.DataFrame, fuel: pd.Series, apart: int = 1) -> pd.DataFrame:
    """One row for each airline, route and window with enough passengers in a month and in the month `apart` before it."""
    d = fares[(fares.pax >= LEAST) & (fares.a != fares.b)][["month", "airline", "a", "b", "win", "pax", "fare", "miles"]]
    far = d[d.miles > 0].groupby(["a", "b"]).miles.median()
    was = d.assign(month=d.month.map(lambda m: shift(m, apart)))
    j = d.merge(was, on=["month", "airline", "a", "b", "win"], suffixes=("", "_was"))
    j["miles"] = far.reindex(pd.MultiIndex.from_frame(j[["a", "b"]])).to_numpy()
    j["dq"], j["dp"] = np.log(j.pax / j.pax_was), np.log(j.fare / j.fare_was)
    paid = {(m, w): fuel_paid(fuel, m, w) for m in {*j.month, *(shift(m, -apart) for m in j.month.unique())} for w in BOUGHT}
    j["fuel"] = [(paid[m, w] - paid[shift(m, -apart), w]) * k / 1000 for m, w, k in zip(j.month, j.win, j.miles)]
    total = seats.groupby(["month", "a", "b"]).seats.sum()
    own = seats.set_index(["month", "a", "b", "airline"]).seats

    def at(s, months, *cols):
        return s.reindex(pd.MultiIndex.from_arrays([months, *(j[c] for c in cols)])).fillna(0).to_numpy()

    before = j.month.map(lambda m: shift(m, -apart))
    now_all, was_all = at(total, j.month, "a", "b"), at(total, before, "a", "b")
    rivals = (now_all - at(own, j.month, "a", "b", "airline")) - (was_all - at(own, before, "a", "b", "airline"))
    with np.errstate(invalid="ignore", divide="ignore"):
        j["rivals"] = rivals / ((now_all + was_all) / 2)
    return j[j.miles.notna() & np.isfinite(j.rivals)].reset_index(drop=True)


def _within(d: pd.DataFrame, columns: list[str], level: list[str]) -> np.ndarray:
    return (d[columns] - d.groupby(level)[columns].transform("mean")).to_numpy(float)


def _cluster(u: np.ndarray, ids: np.ndarray) -> np.ndarray:
    s = pd.DataFrame(u).groupby(ids).sum().to_numpy()
    n = len(s)
    return s.T @ s * n / (n - 1)


def _meat(u: np.ndarray, d: pd.DataFrame) -> np.ndarray:
    """Two-way clustering: by route and by month."""
    route, month = (d.a + d.b).to_numpy(), d.month.to_numpy()
    both = pd.factorize((d.a + d.b + d.month.astype(str)))[0]
    m = _cluster(u, route) + _cluster(u, month) - _cluster(u, both)
    v, w = np.linalg.eigh(m)
    return (w * np.clip(v, 0, None)) @ w.T


def fit(d: pd.DataFrame, instruments: list[str] | None, outcome: str = "dq", level: tuple[str, ...] = ("airline", "month")) -> dict:
    """Two-stage least squares of `outcome` on the fare change, or plain least squares with no instruments. Each airline's month has its own level."""
    d = d[d.groupby(list(level))[outcome].transform("size") > 1]
    z = instruments or ["dp"]
    m = _within(d, [outcome, "dp", *z], list(level))
    y, x, q = m[:, 0], m[:, 1:2], m[:, 2:]
    zz = np.linalg.inv(q.T @ q)
    first = zz @ (q.T @ x)
    hat = q @ first
    b = float((hat.T @ y / (hat.T @ x))[0, 0] if (hat.T @ y).ndim == 2 else (hat.T @ y)[0] / (hat.T @ x)[0, 0])
    e = y - x[:, 0] * b
    var = _meat(hat * e[:, None], d)[0, 0] / float((hat.T @ x)[0, 0]) ** 2
    df = d.month.nunique() - 1
    t = stats.t.ppf(0.975, df)
    out = {"b": b, "se": var ** 0.5, "low": b - t * var ** 0.5, "high": b + t * var ** 0.5, "rows": len(d), "routes": int((d.a + d.b).nunique()), "changes": int(d.month.nunique())}
    if instruments:
        v = zz @ _meat(q * (x[:, 0] - hat[:, 0])[:, None], d) @ zz
        out |= {"F": float(first[:, 0] @ np.linalg.pinv(v) @ first[:, 0] / len(z)), "first": dict(zip(z, first[:, 0].tolist()))}
    return out


def earlier_years(d: pd.DataFrame, flown: pd.DataFrame, back: int, apart: int = 1) -> dict:
    """Whether the fuel instrument also predicts route passengers in the same months `back` years earlier. It should not."""
    r = d.groupby(["month", "a", "b"], as_index=False).agg(fuel=("fuel", "first"))
    n = flown.set_index(["month", "a", "b"]).flown
    now = n.reindex(pd.MultiIndex.from_arrays([r.month - 100 * back, r.a, r.b])).to_numpy(float)
    was = n.reindex(pd.MultiIndex.from_arrays([[shift(m, -apart) - 100 * back for m in r.month], r.a, r.b])).to_numpy(float)
    ok = (now >= 250) & (was >= 250)
    r = r[ok].assign(dq=np.log(now[ok] / was[ok]))
    m = _within(r, ["dq", "fuel"], ["month"])
    b = float(m[:, 1] @ m[:, 0] / (m[:, 1] @ m[:, 1]))
    se = _meat(m[:, 1:2] * (m[:, 0] - b * m[:, 1])[:, None], r)[0, 0] ** 0.5 / float(m[:, 1] @ m[:, 1])
    p = float(2 * stats.t.sf(abs(b / se), r.month.nunique() - 1))
    return {"years_back": back, "b": b, "se": se, "t": b / se, "p": p, "rows": len(r), "predicts": p < 0.05}


def verdict(window: str, est: dict, placebo: list[dict]) -> dict:
    """The rule in the plan, one reason at a time."""
    low, high = PUBLISHED[window]
    why = []
    if est["F"] < STRONG:
        why.append("the instrument is weak")
    if est["high"] - est["low"] > high - low:
        why.append("the interval is wider than the published range")
    if any(p["predicts"] for p in placebo):
        why.append("the instrument also predicts passengers in earlier years")
    return {"used": not why, "why": why}
