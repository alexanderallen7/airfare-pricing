import numpy as np
import pandas as pd
import pytest

from fares import grade as G


def made(better=0.02, seed=3, months=(202608, 202609)):
    r = np.random.default_rng(seed)
    rows = []
    for m in months:
        for a in ("AA", "BB", "CC", "DD", "EE", "FF", "GG", "HH"):
            for i in range(60):
                actual = r.uniform(80, 400)
                rows.append((m, a, f"A{i:02d}", "ZZZ", "2290", int(r.integers(100, 2000)), int(r.integers(60, 900)), actual, actual * np.exp(r.normal(0, 0.10)), actual * np.exp(r.normal(0, 0.10 - better))))
    d = pd.DataFrame(rows, columns=["month", "airline", "a", "b", "win", "n_last", "pax", "actual", "last_month", "regression"])
    return d.assign(moved=d.last_month)


def test_a_better_method_wins_and_an_equal_one_does_not():
    assert G.decide(made(0.05))["adds"]
    same = G.decide(made(0.0))
    assert not same["adds"] and same["publish"] in ("last_month", "moved")
    assert G.decide(made(-0.05))["last_month"]["gap"] > 0


def test_both_rules_have_to_be_beaten():
    d = made(0.05)
    d.loc[d.month == 202609, "moved"] = d.actual * 1.001                       # the second rule is nearly perfect
    d.loc[d.month == 202608, "moved"] = np.nan
    r = G.decide(d)
    assert r["last_month"]["better"] and not r["moved"]["better"] and not r["adds"]
    assert r["publish"] == "moved" and r["moved"]["months"] == 1


def test_an_airlines_month_is_drawn_whole():
    """One airline holds the whole gain, so the interval has to be wide enough to reach zero."""
    d = made(0.0)
    d["regression"] = d.last_month
    d.loc[(d.airline == "AA") & (d.month == 202608), "regression"] = d.actual
    r = G.compare(d, "regression", "last_month")
    assert r["airline_months"] == 16 and r["gap"] < 0 and not r["better"]


def test_ranges_hold_about_as_often_as_they_say():
    d = made(0.0, months=(202605, 202606, 202607, 202608, 202609))
    h = G.held(d, "regression", [202609])
    assert 0.74 < h.held.iloc[0] < 0.86


def test_ranges_only_look_back():
    d = made(0.0, months=(202607, 202608, 202609))
    e = d.copy()
    e.loc[e.month == 202609, "actual"] *= 3
    a, b = (G.ranges(x[x.month < 202609], x[x.month == 202609], "regression") for x in (d, e))
    pd.testing.assert_frame_equal(a, b)


def test_other_scores_by_hand():
    d = pd.DataFrame({"month": 202609, "airline": "AA", "a": "A", "b": "B", "win": "21AP", "n_last": 100, "pax": [100, 300], "actual": [100.0, 200.0], "m": [120.0, 190.0]})
    s = G.other_scores(d, "m")
    assert s["dollars"] == pytest.approx((20 * 100 + 10 * 300) / 400)
    assert s["within10"] == pytest.approx(0.75) and s["signed"] == pytest.approx((0.2 * 100 - 0.05 * 300) / 400)


def test_the_lead_by_month_counts_every_month_the_same():
    d = pd.DataFrame({"month": [1, 1, 2, 3], "airline": "AA", "pax": [100, 300, 9000, 100], "actual": 100.0, "model": [101.0, 101.0, 102.0, 103.0], "rule": [103.0, 103.0, 103.0, 106.0]})
    x = G.by_month(d, "model", "rule")
    assert [round(v, 9) for v in x["each"].values()] == [0.02, 0.01, 0.03] and x["lead"] == pytest.approx(0.02)
    assert x["high"] - x["lead"] == pytest.approx(4.302652729911275 * 0.01 / 3 ** 0.5)
