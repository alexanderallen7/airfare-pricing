"""Entries, exits and Spirit on made-up fares where the true effect is known."""
import numpy as np
import pandas as pd
import pytest

from fares import rivals as R
from fares.demand import shift

MONTHS = [shift(202507, k) for k in range(15)]


def world(entry=-0.08, late=0.10, early=0.03, seed=5):
    """240 routes. Ten gain Breeze in February 2026. Twenty have Spirit until April 2026. United and Delta fly them all."""
    rng, rows, traits = np.random.default_rng(seed), [], []
    for i in range(240):
        a, b, miles, visit = f"A{i:03d}", f"B{i:03d}", float(rng.uniform(300, 2500)), float(rng.uniform(0.3, 0.8))
        entered, spirit = i < 10, 10 <= i < 30
        for m in MONTHS:
            season = 0.20 * visit * np.cos(2 * np.pi * (m % 100) / 12) + 0.00005 * miles * (m >= 202603)
            who = ["UA", "DL"] + (["MX"] if entered and m >= 202602 else []) + (["NK"] if spirit and m <= 202604 else [])
            for al in who:
                traits.append((m, al, a, b, miles, visit, visit / 2))
                for w in ("21AP", "2290"):
                    y = 5 + 0.0002 * miles + season + rng.normal(0, 0.02)
                    if al not in ("MX", "NK"):
                        y += entry * (entered and m >= 202602) + (late if w == "21AP" else early) * (spirit and m >= 202605)
                    rows.append((m, al, a, b, w, 200, float(np.exp(y))))
    fares = pd.DataFrame(rows, columns=["month", "airline", "a", "b", "win", "pax", "fare"])
    return fares, pd.DataFrame(traits, columns=["month", "airline", "a", "b", *R.TRAITS]), pd.Series({f"{x}{i:03d}": i * 2 + (x == "B") for i in range(240) for x in "AB"})


@pytest.fixture(scope="module")
def made():
    return world()


def test_an_entry_is_found_with_its_true_effect_and_nothing_before_it(made):
    fares, traits, cities = made
    on = R.on_route(fares)
    e = R.find_events(on)
    assert len(e) == 10 and set(e.airline) == {"MX"} and set(e.month) == {202602} and set(e.kind) == {"entry"}
    t, c = R.cohorts(fares, traits, e, on, cities)["entry", 202602]
    assert "MX" not in set(t.airline) and not set(t.route) & set(c.route) and t.route.nunique() == 10
    assert not any(r.startswith(("A010", "A029")) for r in c.route)                                # Spirit's routes are left out
    got = R.average([(t[t.win == "21AP"], c[c.win == "21AP"])], ["effect", "earlier"], draws=100)
    assert got["effect"]["b"] == pytest.approx(-0.08, abs=0.01) and got["effect"]["high"] < 0 and abs(got["earlier"]["b"]) < 0.01


def test_spirits_routes_show_the_true_effect_by_window(made):
    fares, traits, cities = made
    t, c = R.spirit_rows(fares, traits, R.on_route(fares), cities)
    assert t.route.nunique() == 20 and R.SPIRIT not in set(t.airline)
    pick = lambda w: [(t[t.win == w], c[c.win == w])]                                                 # noqa: E731
    late, early = R.average(pick("21AP"), ["effect"], 100)["effect"], R.average(pick("2290"), ["effect"], 100)["effect"]
    assert late["b"] == pytest.approx(0.10, abs=0.01) and early["b"] == pytest.approx(0.03, abs=0.01)
    g = R.gap(pick("21AP"), pick("2290"), draws=100)
    assert g["b"] == pytest.approx(0.07, abs=0.015) and g["low"] > 0


def test_seasonal_means_the_opposite_for_an_exit():
    e = pd.DataFrame({"airline": "DL", "a": "ATL", "b": "BOS", "month": 202602, "kind": ["entry", "exit"]})
    flown = pd.DataFrame({"month": [202502], "a": "ATL", "b": "BOS", "operator": "9E", "seats": 500})
    sold = pd.DataFrame({"a": ["ATL"], "b": "BOS", "airline": "DL", "operator": "9E"})
    assert R.seasonal(e, flown, sold).tolist() == [True, False]
    assert R.seasonal(e, flown.assign(month=202511), sold).tolist() == [False, True]
