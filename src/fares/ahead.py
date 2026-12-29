"""Next month's fares, from what was public the day before they came out (docs/plan.md, section 7).

Everything starts from `Known`, which holds the fares, T-100 and price indexes and can be cut at a month. A
forecast for month M is built from `known.before(M)` and nothing else, so no later number can get in.

A group is one airline, one route and one booking window. Its change from last month is split in two:

  the airline's move   what the airline did in that window on all its routes. Forecast from the same change a
                       year earlier, where there is one, and the government's price indexes for the month.
  the route's own      the rest. Forecast from the group's own history, its rivals, its other windows and how
                       full the route ran at that time in earlier years.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
import pandas as pd

from .tables import WINDOWS

MIN_LAST = 100                                      # passengers last month, for a group to get a forecast
MIN_GRADE = 50                                      # passengers in the month itself, for it to be graded
MIN_MATCH = 50                                      # passengers in both months, for a group to count toward an airline's move
RULES = ("last_month", "moved")
KEY = ["airline", "a", "b", "win"]

# How long before travel each window's tickets were bought, as shares by whole months back. From the windows'
# own limits, spread evenly within 21 days, and thinning out after that.
BOUGHT = {"21AP": (0.75, 0.25), "2290": (0.05, 0.50, 0.35, 0.10), "91UP": (0.0, 0.0, 0.05, 0.25, 0.25, 0.20, 0.15, 0.10)}

# Starting values for the few weights that a handful of months cannot settle. Fixed before any test month was scored.
START_INDEX = 0.5                                   # on the producer index
START_BOUGHT = 0.5                                  # on when each window's tickets were bought
START_AIRLINE = 0.7                                 # on how an airline's move differed from the nation's a year earlier
START_PAST = 0.3                                    # on what a route did a year earlier that the inputs do not explain


def shift(month: int, by: int) -> int:
    """yyyymm moved by a number of months."""
    n = (month // 100) * 12 + month % 100 - 1 + by
    return n // 12 * 100 + n % 12 + 1


@dataclass
class Known:
    fares: pd.DataFrame                             # tables.load()
    t100: pd.DataFrame                              # outside.t100()
    index: pd.DataFrame                             # outside.wide(): month by cpi, ppi, fuel
    grid: dict = field(default_factory=dict, repr=False)

    def before(self, month: int) -> "Known":
        """What was public the day before month's tickets came out: tickets and T-100 through the month before,
        prices of fuel and air travel through the month after."""
        last, late = shift(month, -1), shift(month, 1)
        return Known(self.fares[self.fares.month <= last], self.t100[self.t100.month <= last], self.index[self.index.index <= late])

    def wide(self, what: str) -> pd.DataFrame:
        """One column of the fares table, group by month."""
        if what not in self.grid:
            self.grid[what] = self.fares.pivot(index=KEY, columns="month", values=what).astype(float)
        return self.grid[what]


def _mean(values: pd.Series, weights: pd.Series, by) -> pd.Series:
    ok = values.notna() & weights.gt(0)
    v, w, b = values[ok], weights[ok], by[ok] if isinstance(by, pd.Series) else [x[ok] for x in by]
    return (v * w).groupby(b).sum() / w.groupby(b).sum()


def noise(known: Known) -> pd.DataFrame:
    """The variance of each average fare's log that comes only from which tickets were sampled.

    A thin group's own spread is unsteady, so it is averaged with its airline and window's usual spread, which
    counts for as much as 30 tickets.
    """
    n, spread = known.wide("pax"), (known.wide("sd") / known.wide("fare")) ** 2
    series = airline_window(n.index)
    usual = pd.concat([_mean(spread[m], n[m], series) for m in n], axis=1, keys=n.columns).mean(axis=1)
    usual = series.map(usual).fillna(float(usual.median()))
    return (spread.fillna(0) * n + usual.to_numpy()[:, None] * 30).div(n + 30).div(n)


def airline_window(index: pd.MultiIndex) -> pd.Series:
    return pd.Series(index.get_level_values("airline") + "|" + index.get_level_values("win"), index=index)


def moves(known: Known, first: int, second: int, least: int = MIN_MATCH) -> pd.Series:
    """Each airline and window's average change in log fare between two months, over groups present in both.

    Weighted by passengers in the later month, which is the rule in the plan.
    """
    y, n = np.log(known.wide("fare")), known.wide("pax")
    if first not in y or second not in y:
        return pd.Series(dtype=float)
    ok = (n[first] >= least) & (n[second] >= least)
    return _mean((y[second] - y[first])[ok], n[second][ok], airline_window(y.index)[ok])


# ------------------------------------------------------------------------------------ the group's own level
def level(known: Known, month: int, drift: float) -> pd.DataFrame:
    """Where a group's fare stood last month once sampling noise is taken out, in logs.

    A running average over the group's months, each brought up to the next by its airline's move. A month counts
    by how little noise it has, and by how much a route's fare is known to wander (`drift`, a variance a month).
    """
    last = shift(month, -1)
    y, v = np.log(known.wide("fare")), noise(known)
    series = airline_window(y.index)
    mean, var = pd.Series(np.nan, y.index), pd.Series(np.nan, y.index)
    before = None
    for m in [m for m in y.columns if m <= last]:
        if before is not None:
            step = series.map(moves(known, before, m)).fillna(0.0)
            mean, var = mean + step, var + drift
        seen, new = y[m].notna(), mean.isna()
        gain = (var / (var + v[m])).where(~new, 1.0)
        mean = mean.where(~seen, (mean.fillna(y[m]) + gain * (y[m] - mean.fillna(y[m]))))
        var = var.where(~seen, (var * (1 - gain)).where(~new, v[m]))
        before = m
    return pd.DataFrame({"mean": mean, "var": var})


def wander(known: Known) -> float:
    """How much a route's fare moves in a month beyond its airline's move and sampling noise, as a variance."""
    y, n, v = np.log(known.wide("fare")), known.wide("pax"), noise(known)
    series, top, bottom = airline_window(y.index), 0.0, 0.0
    months = list(y.columns)
    for a, b in zip(months, months[1:]):
        ok = (n[a] >= 100) & (n[b] >= 100)
        left = (y[b] - y[a] - series.map(moves(known, a, b)))[ok]
        cap = left.abs().quantile(0.99)                                # a few routes that jump should not set the rule for the rest
        w = n[b][ok]
        top += float((w * (left.clip(-cap, cap) ** 2 - v[a][ok] - v[b][ok])).sum())
        bottom += float(w.sum())
    return max(top / bottom, 1e-5) if bottom else 0.004


# ------------------------------------------------------------------------------------ the airline's move
def filled(index: pd.DataFrame) -> pd.DataFrame:
    """Logs of the indexes, with a missing month inside the series put on the line between its neighbors."""
    return np.log(index.sort_index()).interpolate(limit_area="inside")


def index_terms(known: Known, month: int, seasonal: bool) -> dict[str, float]:
    """What the price indexes say about this month's change, by window.

    With a year-earlier change in hand (`seasonal`), the producer index enters as its change this month less its
    change a year earlier, because the year-earlier fares already carry the season. Without one it enters whole.
    The second term says how much the price of buying a ticket had moved when each window's tickets were bought,
    beyond the average window.
    """
    z = filled(known.index)
    last, year, year_last = shift(month, -1), shift(month, -12), shift(month, -13)
    ppi = z.ppi[month] - z.ppi[last] - ((z.ppi[year] - z.ppi[year_last]) if seasonal else 0.0)
    rise = {k: (z.cpi[shift(month, -k)] - z.cpi[shift(month, -k - 12)]) - (z.cpi[shift(month, -k - 1)] - z.cpi[shift(month, -k - 13)]) for k in range(8)}
    bought = {w: sum(share * rise[k] for k, share in enumerate(shares)) for w, shares in BOUGHT.items()}
    middle = 0.50 * bought["21AP"] + 0.40 * bought["2290"] + 0.10 * bought["91UP"]
    return {"ppi": ppi} | {w: bought[w] - middle for w in WINDOWS}


def year_earlier(known: Known, month: int) -> pd.Series:
    """The airline and window's change into this month a year earlier, pulled toward the window's own national
    change when it rests on few groups. Empty when the tickets do not go back that far."""
    return moves(known, shift(month, -13), shift(month, -12), MIN_LAST)


def airline_terms(known: Known, month: int, series: pd.Index) -> pd.DataFrame:
    """What is known about each airline and window's move this month, in pieces, so that their weights can be learned.

    `past` is the airline's own change a year earlier, the plan's second simple rule. `nation` is the typical
    change in that window a year earlier and `differs` is how far the airline was from it.
    """
    past = year_earlier(known, month)
    seasonal = len(past) > 0
    terms = index_terms(known, month, seasonal)
    out = pd.DataFrame(index=series)
    window = pd.Series(out.index.str.split("|").str[1], series)
    out["nation"], out["past"], out["differs"] = 0.0, 0.0, 0.0
    if seasonal:
        n = known.wide("pax")[shift(month, -12)]
        size = n.groupby(airline_window(n.index)).sum().reindex(past.index)
        nation = _mean(past, size, pd.Series(past.index.str.split("|").str[1], past.index))
        out["nation"] = window.map(nation).fillna(0.0)
        out["past"] = past.reindex(series).fillna(out.nation)
        out["differs"] = out.past - out.nation
    out["ppi"] = terms["ppi"]
    out["bought"] = [terms.get(w, 0.0) for w in window]
    out["seasonal"] = seasonal
    return out


TERMS = ("ppi", "bought", "differs")


def learn_weights(history: list[pd.DataFrame]) -> np.ndarray:
    """The weights on the index terms and on the airline's difference a year earlier. They begin at their fixed
    values and are moved by the months already public.

    Airlines move together, so a month is nearly one observation and not thirty. Months without a year-earlier
    change also carry a season nobody has measured yet, and count for much less.
    """
    start, held = np.array([START_INDEX, START_BOUGHT, START_AIRLINE]), np.eye(3) * 0.25 ** -2
    a, b = held.copy(), held @ start
    for h in history:
        x, y = h[list(TERMS)].to_numpy(float), (h.actual - h.nation).to_numpy(float)
        own, shared = 0.04 ** 2 / np.maximum(h.weight.to_numpy(float) / h.weight.mean(), 0.05), (0.03 if h.seasonal.iloc[0] else 0.08) ** 2
        inverse = np.linalg.inv(np.diag(own) + shared)
        a += x.T @ inverse @ x
        b += x.T @ inverse @ y
    return np.clip(np.linalg.solve(a, b), 0, 1.5)


# ------------------------------------------------------------------------------------ the route's own part
def _full(t: pd.DataFrame, month: int) -> pd.DataFrame:
    return t[t.month == month].set_index(["a", "b"])


def route_terms(known: Known, month: int) -> pd.DataFrame:
    """Seats, flights and how full a route ran, now and at this time in the last three years, from T-100."""
    t, last = known.t100, shift(month, -1)
    out = {}
    for back in (1, 2, 3):
        now, before = _full(t, shift(month, -12 * back)), _full(t, shift(last, -12 * back))
        both = now.index.intersection(before.index)
        now, before = now.loc[both], before.loc[both]
        out[f"full{back}"] = now.flown / now.seats - before.flown / before.seats
        out[f"flown{back}"] = np.log((now.flown + 50) / (before.flown + 50))
        out[f"seats{back}"] = np.log((now.seats + 50) / (before.seats + 50))
    a, b, year = _full(t, last), _full(t, shift(last, -1)), _full(t, shift(last, -12))
    both, same = a.index.intersection(b.index), a.index.intersection(year.index)
    out["seats_month"] = np.log((a.seats[both] + 50) / (b.seats[both] + 50))
    out["seats_year"] = np.log((a.seats[same] + 50) / (year.seats[same] + 50))
    out["full_now"] = a.flown / a.seats
    out["full_year"] = (a.flown / a.seats)[same] - (year.flown / year.seats)[same]
    d = pd.DataFrame(out)
    return pd.DataFrame({"full_season": d[["full1", "full2", "full3"]].mean(axis=1), "flown_season": d[["flown1", "flown2", "flown3"]].mean(axis=1),
                         "seats_season": d[["seats1", "seats2", "seats3"]].mean(axis=1), "seats_month": d.seats_month, "seats_year": d.seats_year,
                         "full_now": d.full_now, "full_year": d.full_year}).clip(-1.5, 1.5)


OWN = ("gap", "own_move", "own_move2", "noise", "size", "size_move", "one_way", "one_way_move", "miles", "rivals", "rival_price", "rival_move", "ladder",
       "short_move", "mid_move", "route_move", "end_move", "early_share", "full_season", "flown_season", "seats_season", "seats_month", "seats_year",
       "full_now", "full_year", "end_flown", "win_code")
STEADY = ("end_flown", "flown_season", "full_season", "seats_season", "ladder", "own_move", "own_move2", "gap", "size_move", "one_way_move")


def inputs(known: Known, month: int, drift: float, least: int = MIN_LAST) -> pd.DataFrame:
    """One row for each group with enough passengers last month, with every input to its forecast."""
    last, prior, older = shift(month, -1), shift(month, -2), shift(month, -3)
    fare, n = known.wide("fare"), known.wide("pax").fillna(0)
    y = np.log(fare)
    series = airline_window(y.index)
    keep = n[last] >= least
    nothing = pd.Series(np.nan, y.index)
    has = lambda m: m in y.columns                                                                        # noqa: E731

    def own(m1, m2):
        """A group's change beyond its airline's, with thin groups pulled toward zero."""
        if not (has(m1) and has(m2)):
            return nothing
        size = np.minimum(n[m1], n[m2])
        return (y[m2] - y[m1] - series.map(moves(known, m1, m2))) * size / (size + 50)

    lv = level(known, month, drift)
    move = own(prior, last)
    d = pd.DataFrame({"last": y[last], "level": lv["mean"], "series": series, "n_last": n[last]})
    d["gap"] = d["level"] - d["last"]
    d["own_move"], d["own_move2"] = move, own(older, prior)
    d["noise"] = np.sqrt(noise(known)[last])
    d["size"] = np.log(n[last].clip(lower=1))
    d["size_move"] = np.log((n[last] + 20) / (n[prior] + 20)) if has(prior) else np.nan
    share = known.wide("one_way")
    d["one_way"], d["one_way_move"] = share[last], (share[last] - share[prior]) if has(prior) else np.nan
    d["miles"] = np.log(known.wide("miles").max(axis=1).clip(lower=50))
    f = d.reset_index()

    # rivals in the same window on the same route, last month
    big = f[f.n_last >= MIN_MATCH].assign(dollars=lambda x: np.exp(x["last"]) * x.n_last, moved=lambda x: x.own_move.fillna(0) * x.n_last)
    by = ["a", "b", "win"]
    f = f.merge(big.groupby(by, as_index=False).agg(names=("airline", "nunique"), all_n=("n_last", "sum"), all_d=("dollars", "sum"), all_m=("moved", "sum")), on=by, how="left")
    mine = (f.n_last >= MIN_MATCH).astype(float) * f.n_last
    left = f.all_n.fillna(0) - mine
    alone = left < MIN_MATCH
    f["rivals"] = (f.names.fillna(1) - 1).clip(lower=0)
    f["rival_price"] = (np.log(((f.all_d - np.exp(f["last"]) * mine) / left).where(~alone)) - f["last"]).clip(-2, 2)
    f["rival_move"] = ((f.all_m - f.own_move.fillna(0) * mine) / left).where(~alone)

    # the airline's other windows on this route, next to how far apart its windows usually are
    usual = _mean(d["last"][keep], d.n_last[keep], series[keep])
    f["over"] = f["last"] - f.series.map(usual)
    b2 = f[f.n_last >= MIN_MATCH].assign(o=lambda x: x.over * x.n_last)
    f = f.merge(b2.groupby(["airline", "a", "b"], as_index=False).agg(o_all=("o", "sum"), o_n=("n_last", "sum")), on=["airline", "a", "b"], how="left")
    left = f.o_n.fillna(0) - mine
    f["ladder"] = (((f.o_all - f.over * mine) / left).where(left >= MIN_MATCH) - f.over).clip(-2, 2)
    for name, w in (("short_move", "21AP"), ("mid_move", "2290")):
        t = f.loc[f.win == w, ["airline", "a", "b", "own_move"]].rename(columns={"own_move": name})
        f = f.merge(t, on=["airline", "a", "b"], how="left")
        f.loc[f.win == w, name] = np.nan

    # the route as a whole, and everything at its two airports
    w = f.n_last.where(f.own_move.notna(), 0)
    f["m"], f["w"] = f.own_move.fillna(0) * w, w
    route = f.groupby(["a", "b"])[["m", "w"]].transform("sum")
    f["route_move"] = (route.m - f.m) / (route.w - f.w + 100)
    ends = pd.concat([f[["a", "m", "w"]].rename(columns={"a": "x"}), f[["b", "m", "w"]].rename(columns={"b": "x"})]).groupby("x")[["m", "w"]].sum()
    f["end_move"] = sum((f[e].map(ends.m) - route.m) / (f[e].map(ends.w) - route.w + 500) for e in ("a", "b")) / 2
    early = f.assign(e=(f.win != "21AP") * f.n_last).groupby(["airline", "a", "b"])[["e", "n_last"]].transform("sum")
    f["early_share"] = early.e / early.n_last.clip(lower=1)

    t = route_terms(known, month).reset_index()
    f = f.merge(t, on=["a", "b"], how="left")
    seats = t.assign(s=_full(known.t100, last).seats.reindex(pd.MultiIndex.from_frame(t[["a", "b"]])).fillna(0).to_numpy())
    seats["fs"] = seats.flown_season.fillna(0) * seats.s
    ends = pd.concat([seats[["a", "fs", "s"]].rename(columns={"a": "x"}), seats[["b", "fs", "s"]].rename(columns={"b": "x"})]).groupby("x")[["fs", "s"]].sum()
    pull = ends.fs / ends.s.clip(lower=1)
    f["end_flown"] = (f.a.map(pull) + f.b.map(pull)) / 2
    f["win_code"] = f.win.map({w: i for i, w in enumerate(WINDOWS)}).astype(float)

    f["month"] = month
    f = f[f.n_last >= least].reset_index(drop=True)
    return f[["month", *KEY, "series", "n_last", "last", "level", *OWN]]
