"""The forecast: nothing from the future gets in, and each piece does what the plan says."""
import numpy as np
import pandas as pd
import pytest

from fares import ahead as A
from fares import models as Q
from tests.made_up import scramble_after, world


@pytest.fixture(scope="module")
def known():
    return world()


def test_months_step_over_a_new_year():
    assert A.shift(202512, 1) == 202601 and A.shift(202601, -1) == 202512
    assert A.shift(202610, -12) == 202510 and A.shift(202609, -13) == 202508


@pytest.mark.parametrize("month", [202512, 202609])
def test_nothing_after_the_cutoff_reaches_an_input_or_a_forecast(known, month):
    twin = scramble_after(known, month)
    real, fake = Q.prepare(known, month), Q.prepare(twin, month)
    pd.testing.assert_frame_equal(real.x, fake.x)
    pd.testing.assert_frame_equal(real.terms, fake.terms)
    methods = list(Q.METHODS)
    a, b = Q.walk(known, [month]), Q.walk(twin, [month])
    pd.testing.assert_frame_equal(a[[*A.KEY, *methods]], b[[*A.KEY, *methods]])
    assert not np.allclose(a.actual, b.actual)                     # the answers did change, so the check has teeth


def test_the_cutoff_keeps_what_was_public_and_drops_the_rest(known):
    k = known.before(202609)
    assert k.fares.month.max() == 202608 and k.t100.month.max() == 202608
    assert k.index.index.max() == 202610


def test_a_change_to_last_month_does_change_the_forecast(known):
    k = A.Known(known.fares.assign(fare=known.fares.fare.where(known.fares.month != 202608, known.fares.fare * 1.1)), known.t100, known.index)
    a, b = Q.walk(known, [202609]), Q.walk(k, [202609])
    assert (b.last_month / a.last_month).round(6).eq(1.1).all()
    assert (b.regression / a.regression).median() > 1.02


def test_the_second_rule_is_last_month_times_the_airlines_change_a_year_earlier(known):
    d = Q.walk(known, [202609])
    y = known.fares[(known.fares.airline == "XX") & (known.fares.win == "2290")].pivot(index=["a", "b"], columns="month", values=["fare", "pax"])
    change = np.average(np.log(y["fare"][202509] / y["fare"][202508]), weights=y["pax"][202509])
    g = d[(d.airline == "XX") & (d.win == "2290")]
    assert np.allclose(g.moved / g.last_month, np.exp(change))


def test_there_is_no_second_rule_before_the_tickets_go_back_a_year(known):
    assert Q.walk(known, [202607]).moved.isna().all()
    assert Q.walk(known, [202608]).moved.notna().all()


def test_a_season_that_repeats_is_used(known):
    d = Q.walk(known, [202608, 202609])
    assert Q.miss(d, "moved") < 0.8 * Q.miss(d, "last_month")
    assert Q.miss(d, "regression") < 0.95 * Q.miss(d, "moved")


def test_only_groups_with_enough_passengers_last_month_get_a_forecast(known):
    f = known.fares.copy()
    f.loc[(f.month == 202608) & (f.a == "AAA"), "pax"] = 99
    x = Q.prepare(A.Known(f, known.t100, known.index), 202609).x
    assert "AAA" not in set(x.a) and x.n_last.min() >= A.MIN_LAST


def test_the_score_by_hand():
    d = pd.DataFrame({"m": [110.0, 90.0, 500.0], "actual": [100.0, 100.0, 100.0], "pax": [300, 100, 49]})
    assert Q.miss(d, "m") == pytest.approx(0.10)                   # the group of 49 is not graded
    d.loc[1, "m"] = 50.0
    assert Q.miss(d, "m") == pytest.approx((0.10 * 300 + 0.50 * 100) / 400)


def test_a_missing_index_month_is_put_between_its_neighbors(known):
    z = A.filled(known.index)
    assert z.cpi[202510] == pytest.approx((z.cpi[202509] + z.cpi[202511]) / 2)


def test_the_booking_shares_add_to_one():
    for shares in A.BOUGHT.values():
        assert sum(shares) == pytest.approx(1)


def test_rivals_are_the_other_airlines_on_the_route():
    f = world().fares
    keep = ~((f.a == "AAA") & (f.b == "BBB") & (f.airline != "XX"))
    f = f[keep & ~((f.a == "AAA") & (f.b == "CCC") & (f.airline == "ZZ"))]
    k = A.Known(f, world().t100, world().index)
    x = Q.prepare(k, 202609).x.set_index(A.KEY)
    assert x.rivals["XX", "AAA", "BBB", "2290"] == 0 and np.isnan(x.rival_price["XX", "AAA", "BBB", "2290"])
    assert x.rivals["XX", "AAA", "CCC", "2290"] == 1 and x.rivals["XX", "AAA", "DDD", "2290"] == 2
    p = f[(f.month == 202608) & (f.a == "AAA") & (f.b == "CCC") & (f.win == "2290")].set_index("airline").fare
    assert x.rival_price["XX", "AAA", "CCC", "2290"] == pytest.approx(np.log(p["YY"] / p["XX"]))


def test_other_weights_change_the_forecast_and_are_put_back(known):
    kept = A.START_AIRLINE, A.START_PAST
    same, other = Q.with_weights(known, [202609], *kept), Q.with_weights(known, [202609], 0.0, 0.0)
    assert (A.START_AIRLINE, A.START_PAST) == kept
    pd.testing.assert_frame_equal(same, Q.walk(known, [202609]))
    assert not np.allclose(same.regression, other.regression)
    a, b = Q.with_weights(known, [202607], *kept), Q.with_weights(known, [202607], 0.0, 0.0)
    assert np.allclose(a.regression, b.regression)                 # before the tickets go back a year they do nothing
