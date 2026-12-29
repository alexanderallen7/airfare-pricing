"""One flight selling out, under three ways to set the fare (docs/plan.md, section 10 and amendment 25).

This is a simulation. The demand in it is assumed, from published ranges and average fares, and nothing here says
what a real flight would have earned. site/js/simulate.js is the same code for the browser, and a test holds the two together.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np

WINDOWS = (("early", 60), ("middle", 69), ("late", 22))                    # days on sale in each: 150 to 91, 90 to 22, 21 to 0
LEVELS = ((0.7, 0.25), (1.0, 0.5), (1.3, 0.25))                                  # slow, normal and busy flights, and their odds
GRID = np.arange(50.0, 901.0, 10.0)
CASES = {"low": (0.787, 0.595), "middle": (1.3, 0.9), "high": (1.743, 1.428)}     # early and late buyers' sensitivity
RULES = ("today", "fixed", "ladder", "seats")          # today is the average fare paid in each window, and is not chosen by anything here


@dataclass
class Flight:
    seats: int
    fares: tuple[float, float, float]                 # the average fare paid in each window, r
    buyers: tuple[float, float, float]                # who would buy at that fare on a normal flight, all windows
    sensitivity: tuple[float, float]                  # early and middle, then late
    grid: np.ndarray = field(default_factory=lambda: GRID)
    days: tuple[int, int, int] = tuple(n for _, n in WINDOWS)
    levels: tuple = LEVELS

    def e(self, w: int) -> float:
        return self.sensitivity[1] if w == 2 else self.sensitivity[0]

    def share(self, w: int, fare):
        """Shoppers who would pay the fare, as a share of everyone who looks."""
        return np.exp(-self.e(w) * np.asarray(fare, float) / self.fares[w])

    def shoppers(self, w: int) -> float:
        """Everyone who looks at the flight in a window, so that `buyers` of them would pay the average fare."""
        return self.buyers[w] * np.exp(self.e(w))


def poisson(mean: float, top: int) -> np.ndarray:
    """Odds of 0, 1, ... top arrivals, with everything above in the last one."""
    p = np.zeros(top + 1)
    p[0] = np.exp(-mean)
    for k in range(1, top + 1):
        p[k] = p[k - 1] * mean / k
    p[top] = max(0.0, 1.0 - p[:top].sum())
    return p


def seats_sold(mean: float, seats: int) -> float:
    """Average seats sold when the number of buyers is Poisson and the plane has only so many."""
    p, below, sold = np.exp(-mean), 0.0, 0.0
    for k in range(seats):
        below += p
        sold += k * p
        p *= mean / (k + 1)
    return sold + seats * (1.0 - below)


def by_window(f: Flight, fares) -> tuple[float, float, np.ndarray]:
    """Average revenue, seats sold and seats sold by window, for one fare in each window. Exact, no random draws."""
    sold = np.zeros(3)
    for level, odds in f.levels:
        done = mean = 0.0
        for w in range(3):
            mean += level * f.shoppers(w) * float(f.share(w, fares[w]))
            now = seats_sold(mean, f.seats)
            sold[w] += odds * (now - done)
            done = now
    return float(sold @ np.asarray(fares, float)), float(sold.sum()), sold


def _tables(f: Flight) -> tuple[np.ndarray, np.ndarray]:
    """Buyers at each fare on the grid, by window, and seats sold for any number of buyers (on a fine scale)."""
    m = np.array([f.shoppers(w) * f.share(w, f.grid) for w in range(3)])
    return m, np.array([seats_sold(x / 4, f.seats) for x in range(0, int(4 * (f.levels[-1][0] * m[:, 0].sum() + 2)))])


def best_fixed(f: Flight) -> tuple[float, float, float]:
    best = max(f.grid, key=lambda p: by_window(f, (p, p, p))[0])
    return (float(best),) * 3


def best_ladder(f: Flight) -> tuple[float, float, float]:
    """The best three fares that never fall as the date nears."""
    m, s = _tables(f)
    at = np.arange(len(s)) / 4
    n = len(f.grid)
    i, j = np.triu_indices(n)                                                                        # early <= middle
    total, base = np.full((len(i), n), -np.inf), 0.0
    keep = np.arange(n)[None, :] >= j[:, None]                                                          # middle <= late
    base = np.zeros((len(i), n))
    for level, odds in f.levels:
        a = level * m[0][i]
        b = a + level * m[1][j]
        sa, sb = np.interp(a, at, s), np.interp(b, at, s)
        c = np.interp(b[:, None] + level * m[2][None, :], at, s)
        base += odds * ((f.grid[i] * sa + f.grid[j] * (sb - sa))[:, None] + f.grid[None, :] * (c - sb[:, None]))
    total = np.where(keep, base, -np.inf)
    # the fine scale is only for the search: the few best are worked out exactly
    top = np.argsort(-total, axis=None, kind="stable")[:20]
    fares = [(float(f.grid[i[k // n]]), float(f.grid[j[k // n]]), float(f.grid[k % n])) for k in top]
    return max(fares, key=lambda x: (by_window(f, x)[0], x))


def best_by_seats(f: Flight) -> tuple[np.ndarray, float]:
    """The fare for each day and number of seats left, and what the flight is worth with all of them, on average demand.

    prices[d, n] is an index into the grid. Day 0 is the first day on sale. A fare is held for a day, and a day's
    buyers past the last seat are turned away.
    """
    window = [w for w in range(3) for _ in range(f.days[w])]
    value = np.zeros(f.seats + 1)
    prices = np.zeros((len(window), f.seats + 1), dtype=int)
    chances = {}
    for w in range(3):
        mean = f.shoppers(w) * f.share(w, f.grid) / f.days[w]
        top = int(np.ceil(mean[0] + 8 * np.sqrt(mean[0]) + 4))
        chances[w] = np.array([poisson(x, top) for x in mean])
    n = np.arange(f.seats + 1)
    for d in range(len(window) - 1, -1, -1):
        p = chances[window[d]]
        k = np.arange(p.shape[1])
        sold = np.minimum(k[None, :], n[:, None])
        left = value[n[:, None] - sold]
        worth = f.grid[:, None] * (p @ sold.T) + p @ left.T
        prices[d] = np.argmax(worth, axis=0)
        value = worth[prices[d], n]
    return prices, float(value[-1])


def outcome(f: Flight, prices: np.ndarray) -> tuple[float, float]:
    """Average revenue and seats sold when the fare follows a table of days and seats left. Exact, over the three demand levels."""
    window = [w for w in range(3) for _ in range(f.days[w])]
    revenue = seats = 0.0
    n = np.arange(f.seats + 1)
    for level, odds in f.levels:
        at = np.zeros(f.seats + 1)
        at[-1] = 1.0
        for d, w in enumerate(window):
            fare = f.grid[prices[d]]
            mean = level * f.shoppers(w) * f.share(w, fare) / f.days[w]
            top = int(np.ceil(mean.max() + 8 * np.sqrt(mean.max()) + 4))
            p = np.array([poisson(x, top) for x in mean])
            sold = np.minimum(np.arange(top + 1)[None, :], n[:, None])
            revenue += odds * float((at[:, None] * p * sold * fare[:, None]).sum())
            now = np.zeros(f.seats + 1)
            np.add.at(now, (n[:, None] - sold).ravel(), (at[:, None] * p).ravel())
            at = now
        seats += odds * float(at @ (f.seats - n))
    return revenue, seats


class Draws:
    """The mulberry32 random numbers, one stream for each flight, so the browser can draw the same ones."""

    def __init__(self, flights: int, seed: int):
        self.state = (np.arange(flights, dtype=np.uint64) * 2654435761 + seed).astype(np.uint32)

    def next(self, on: np.ndarray) -> np.ndarray:
        with np.errstate(over="ignore"):
            a = (self.state[on] + np.uint32(0x6D2B79F5)).astype(np.uint32)
            self.state[on] = a
            t = (a ^ (a >> np.uint32(15))) * (a | np.uint32(1))
            t = (t + (t ^ (t >> np.uint32(7))) * (t | np.uint32(61))) ^ t
            return ((t ^ (t >> np.uint32(14))).astype(np.uint32)) / 4294967296.0


def play(f: Flight, rules: dict[str, np.ndarray], flights: int, seed: int = 20261228) -> dict:
    """The same random shoppers under every rule. A rule is a table of fares in dollars by day and seats left.

    Each shopper has a most they would pay. They buy if the fare is no higher and a seat is left. Returns revenue and
    seats for each rule and flight, and the demand level of each flight.
    """
    u = Draws(flights, seed)
    every = np.arange(flights)
    x = u.next(every)
    level = np.select([x < f.levels[0][1], x < f.levels[0][1] + f.levels[1][1]], [f.levels[0][0], f.levels[1][0]], f.levels[2][0])
    left = {r: np.full(flights, f.seats) for r in rules}
    earned = {r: np.zeros(flights) for r in rules}
    d = 0
    for w in range(3):
        for _ in range(f.days[w]):
            fare = {r: t[d][left[r]] for r, t in rules.items()}
            x, mean = u.next(every), level * f.shoppers(w) / f.days[w]
            p = np.exp(-mean)
            total, k = p.copy(), np.zeros(flights, dtype=int)
            while (more := (x > total) & (k < 200)).any():                                        # the count by running up the odds
                k[more] += 1
                p[more] *= mean[more] / k[more]
                total[more] += p[more]
            for i in range(int(k.max(initial=0))):
                on = np.flatnonzero(k > i)
                pays = -np.log(1.0 - u.next(on)) * f.fares[w] / f.e(w)
                for r in rules:
                    buys = on[(pays >= fare[r][on]) & (left[r][on] > 0)]
                    left[r][buys] -= 1
                    earned[r][buys] += fare[r][buys]
            d += 1
    return {"level": level, "revenue": earned, "seats": {r: f.seats - left[r] for r in rules}}


def as_table(f: Flight, fares) -> np.ndarray:
    """One fare for each window, in the shape `play` takes."""
    return np.repeat(np.asarray(fares, float), f.days)[:, None] * np.ones(f.seats + 1)


def set_buyers(seats: int, fares, mix, sensitivity, full: float) -> tuple[float, float, float]:
    """Buyers in each window at the average fares, split like the tickets, so the average flight ends up this full."""
    low, high = 0.0, 5.0 * seats
    for _ in range(80):
        mid = (low + high) / 2
        f = Flight(seats, tuple(fares), tuple(mid * x for x in mix), sensitivity)
        low, high = (mid, high) if by_window(f, fares)[1] < full * seats else (low, mid)
    return tuple(float(mid * x) for x in mix)


def solve(f: Flight) -> dict:
    """Every rule's fares and its exact averages."""
    fixed, ladder = best_fixed(f), best_ladder(f)
    prices, _ = best_by_seats(f)
    out = {}
    for name, fares in (("today", tuple(f.fares)), ("fixed", fixed), ("ladder", ladder)):
        revenue, sold, _ = by_window(f, fares)
        out[name] = {"fares": fares, "revenue": revenue, "seats": sold}
    revenue, sold = outcome(f, prices)
    out["seats"] = {"prices": prices, "revenue": revenue, "seats": sold}
    return out
