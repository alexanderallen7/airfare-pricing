"""Normal fares: a route never helps to predict itself, and a planted oddity is found."""
import numpy as np
import pandas as pd
import pytest

from fares import normal as N
from fares import windows as W

AIRPORTS = [f"A{chr(65 + i)}{chr(65 + i)}" for i in range(14)]
MONTHS = [202507, 202508, 202509, 202607, 202608, 202609]


def world(seed=3):
    r = np.random.default_rng(seed)
    pairs = [(a, b) for i, a in enumerate(AIRPORTS) for b in AIRPORTS[i + 1:]]
    fares, flows, traffic = [], [], []
    for a, b in pairs:
        miles = float(r.integers(200, 2500))
        for t in MONTHS:
            traffic.append((t, a, b, 60.0, 9000.0, 7200.0, miles))
            for c in ("XX", "WN"):
                for i, w in enumerate(("21AP", "2290", "91UP")):
                    n, fare = int(r.integers(100, 600)), float(np.exp(4 + 0.0004 * miles - 0.2 * i + 0.2 * (c == "XX") + r.normal(0, 0.05)))
                    fares.append((t, c, a, b, w, n, fare, miles))
                    for one in (True, False):
                        for o, d, k in ((a, b, n // 3), (b, a, n // 6)):
                            flows.append((t, c, o, d, w, one, k, k * fare))
    f = pd.DataFrame(fares, columns=["month", "airline", "a", "b", "win", "pax", "fare", "miles"])
    odd = (f.airline == "XX") & (f.a == "AAA") & (f.b == "ABB")
    f.loc[odd, "fare"] *= 1.8
    return (f, pd.DataFrame(flows, columns=["month", "airline", "origin", "dest", "win", "one_way", "pax", "dollars"]),
            pd.DataFrame(traffic, columns=["month", "a", "b", "flights", "seats", "flown", "miles"]), pd.Series(range(14), AIRPORTS))


@pytest.fixture(scope="module")
def made():
    w = world()
    x = N.traits(*w)
    d = N.frame(w[0], x)
    return w, x, d, d.join(pd.concat([N._fold(d, k) for k in range(N.FOLDS)]))


def test_a_route_sits_in_one_fold_and_its_fares_never_reach_its_own_prediction(made):
    d = made[2]
    assert d.groupby(["a", "b"]).fold.nunique().max() == 1
    own = d.fold == 2
    fake = d.assign(fare=d.fare.where(~own, np.random.default_rng(1).uniform(15, 2000, len(d)))).assign(y=lambda q: np.log(q.fare))
    pd.testing.assert_frame_equal(N._fold(d, 2), N._fold(fake, 2))


def test_the_airport_measures_leave_the_route_out(made):
    fares, flows, t100, cities = made[0]
    x = made[1].set_index(["month", "airline", "a", "b"])[["visitors_high", "visitors_low", "ahead_high", "ahead_low"]]
    here = flows[["origin", "dest"]].isin(["AAA", "ABB"]).all(axis=1)
    y = N.traits(fares, flows.assign(pax=flows.pax.where(~here | (flows.win == "21AP"), 1)), t100, cities).set_index(["month", "airline", "a", "b"])[x.columns]
    same = x.index.get_level_values("a").isin(["AAA"]) & x.index.get_level_values("b").isin(["ABB"])
    assert np.allclose(x[same], y[same])                           # the route's own tickets changed, and its own measures did not
    assert not np.allclose(x[~same], y[~same])                     # other routes at those airports do see the change


def test_no_input_is_a_fare(made):
    fares, flows, t100, cities = made[0]
    pd.testing.assert_frame_equal(made[1], N.traits(fares.assign(fare=1.0), flows.assign(dollars=1.0), t100, cities))


def test_the_review_list_puts_the_odd_route_first_with_its_dollars(made):
    v = N.review(made[3], "curve")
    top = v[(v.airline == "XX") & (v["rank"] == 1)].iloc[0]
    assert (top.a, top.b) == ("AAA", "ABB") and 0.6 < top.gap < 1.0 and 0.6 < top.gap_year_ago < 1.0
    assert top.dollars == pytest.approx((top.fare - top.normal_fare) * top.passengers)
    assert top.passengers == pytest.approx(top.pax * 2.5) and (v.pax >= N.LEAST).all()


def test_a_better_method_has_to_be_better_by_more_than_chance(made):
    d = made[3].assign(good=lambda q: q.fare * 1.01, same=lambda q: q.curve)
    assert N.compare(d, "good", draws=200)["better"] and not N.compare(d, "same", draws=200)["better"]


def test_late_against_middle_uses_the_same_routes_and_months():
    d = pd.DataFrame([("G4", 202601, "A", "B", "21AP", 100, 60.0), ("G4", 202601, "A", "B", "2290", 300, 100.0), ("G4", 202601, "A", "C", "21AP", 900, 500.0),
                      ("G4", 202601, "A", "C", "2290", 10, 100.0)], columns=["airline", "month", "a", "b", "win", "pax", "fare"])
    g = W.gap(W.pairs(d))
    assert g.gap == pytest.approx(-0.4) and g.lower == 1 and g.cells == 1


def test_the_gap_by_ticket_kind_adds_both_directions():
    f = pd.DataFrame([(202601, "G4", o, d, w, one, 50, 50 * p) for o, d in (("A", "B"), ("B", "A")) for one in (True, False) for w, p in (("21AP", 80.0), ("2290", 100.0))],
                     columns=["month", "airline", "origin", "dest", "win", "one_way", "pax", "dollars"])
    k = W.ticket_kinds(f)
    assert (k.pax == 100).all() and len(k) == 4
    assert W.by(W.pairs(k, "one_way"), "one_way").gap.tolist() == pytest.approx([-0.2, -0.2])
