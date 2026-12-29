"""A small made-up world with the same columns as the real tables, for tests that must run anywhere."""
import numpy as np
import pandas as pd

from fares import ahead as A

MONTHS = [A.shift(202507, i) for i in range(15)]
AIRPORTS = ["AAA", "BBB", "CCC", "DDD", "EEE", "FFF", "GGG", "HHH", "JJJ", "KKK"]


def world(seed: int = 1, repeat: float = 1.0) -> A.Known:
    """Fares with an airline season that comes back every year (`repeat` is how much of it), and traffic to match."""
    r = np.random.default_rng(seed)
    pairs = [(a, b) for i, a in enumerate(AIRPORTS) for b in AIRPORTS[i + 1:]]
    airlines, windows = ["XX", "YY", "ZZ"], ["21AP", "2290", "91UP"]
    season = {(c, w, m): r.normal(0, 0.10) for c in airlines for w in windows for m in range(1, 13)}
    route = {(p, m): r.normal(0, 0.05) for p in pairs for m in range(1, 13)}
    rows, traffic = [], []
    for a, b in pairs:
        miles = int(r.integers(200, 2500))
        for c in airlines:
            base = 4.4 + 0.0002 * miles + r.normal(0, 0.15)
            for i, w in enumerate(windows):
                for t in MONTHS:
                    k = t % 100
                    fade = repeat if t >= 202607 else 1.0
                    true = base - 0.2 * i + fade * (season[c, w, k] + route[(a, b), k]) + 0.005 * MONTHS.index(t)
                    n = int(r.integers(120, 900))
                    rows.append((t, c, a, b, w, n, float(np.exp(true + r.normal(0, 0.5 / np.sqrt(n)))), float(np.exp(true) * 0.5), 0.4 + r.normal(0, 0.03), miles))
        for t in [A.shift(202201, i) for i in range(57)]:
            seats = 9000 + r.integers(-300, 300)
            traffic.append((t, a, b, 60.0, float(seats), float(seats * np.clip(0.8 + route[(a, b), t % 100], 0.2, 0.99)), float(miles)))
    fares = pd.DataFrame(rows, columns=["month", "airline", "a", "b", "win", "pax", "fare", "sd", "one_way", "miles"])
    t100 = pd.DataFrame(traffic, columns=["month", "a", "b", "flights", "seats", "flown", "miles"])
    span = [A.shift(202301, i) for i in range(47)]
    index = pd.DataFrame({n: 300 * np.exp(np.cumsum(r.normal(0.002, 0.02, len(span)))) for n in ("cpi", "ppi", "fuel")}, index=pd.Index(span, name="month"))
    index.loc[202510, "cpi"] = np.nan
    return A.Known(fares, t100, index)


def scramble_after(known: A.Known, month: int, seed: int = 9) -> A.Known:
    """The same world with every number that was not public before month's tickets came out replaced by noise."""
    r = np.random.default_rng(seed)
    f, t, x = known.fares.copy(), known.t100.copy(), known.index.copy()
    late = f.month >= month
    f.loc[late, "fare"], f.loc[late, "sd"] = r.uniform(20, 900, late.sum()), r.uniform(1, 400, late.sum())
    f.loc[late, "pax"], f.loc[late, "one_way"] = r.integers(1, 5000, late.sum()).astype(f.pax.dtype), r.uniform(0, 1, late.sum())
    late = t.month >= month
    for c in ("seats", "flown", "flights"):
        t.loc[late, c] = r.uniform(1, 90000, late.sum())
    late = x.index > A.shift(month, 1)
    x.loc[late] = r.uniform(1, 9000, (late.sum(), x.shape[1]))
    return A.Known(f, t, x)
