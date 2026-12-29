"""The response to price: known answers on made-up routes, a weak instrument is called weak, and seats add up."""
import numpy as np
import pandas as pd
import pytest

from fares import demand as D


def made_up(strength=0.10, true=-1.2, seed=3):
    rng, rows = np.random.default_rng(seed), []
    miles, fuel = rng.uniform(0.2, 2.6, 400), rng.normal(0, 0.8, 15)
    for m in range(15):
        shock = rng.normal(0, 0.10, 400)                                    # demand pushes the fare up as well as the passengers
        dp = strength * fuel[m] * miles + 0.6 * shock + rng.normal(0, 0.03, 400)
        rows.append(pd.DataFrame({"month": 202501 + m, "a": [f"A{i:03d}" for i in range(400)], "b": "ZZZ", "airline": np.where(np.arange(400) % 2, "DL", "AA"),
                                  "fuel": fuel[m] * miles, "dp": dp, "dq": true * dp + shock + rng.normal(0, 0.05, 400)}))
    return pd.concat(rows, ignore_index=True)


def test_the_instrument_finds_the_true_answer_and_the_plain_regression_does_not():
    d = made_up()
    e, plain = D.fit(d, ["fuel"]), D.fit(d, None)
    assert e["F"] > 10 and abs(e["b"] + 1.2) < 0.15 and e["low"] < -1.2 < e["high"] and plain["b"] > -0.9


def test_a_weak_instrument_is_never_used():
    e = D.fit(made_up(strength=0.0), ["fuel"])
    v = D.verdict("21AP", e, [])
    assert e["F"] < 10 and not v["used"] and "the instrument is weak" in v["why"]
    good = {"F": 50.0, "low": -1.0, "high": -0.8}
    assert D.verdict("21AP", good, [{"predicts": False}])["used"] and not D.verdict("21AP", good, [{"predicts": True}])["used"]


def test_seats_go_to_the_airline_that_sold_them_and_add_up():
    flown = pd.DataFrame({"month": 202601, "a": ["ATL", "ATL", "ATL", "ATL"], "b": ["PBI", "PBI", "ORD", "ORD"], "operator": ["DL", "OO", "OO", "HA"], "seats": [1000, 400, 300, 50]})
    sold = pd.DataFrame({"month": 202601, "a": "ATL", "b": ["DJT", "DJT", "DJT"], "operator": ["DL", "OO", "OO"], "airline": ["DL", "DL", "UA"], "n": [90, 30, 10]})
    s = D.seats_by_airline(flown, sold).set_index(["b", "airline"]).seats
    assert s[("DJT", "DL")] == pytest.approx(1300) and s[("DJT", "UA")] == pytest.approx(100) and s[("ORD", "OO")] == 300 and s[("ORD", "AS")] == 50 and s.sum() == 1750


def test_the_fuel_price_is_from_when_the_ticket_was_bought():
    fuel = pd.Series({202510: 1.0, 202511: 2.0, 202512: 3.0, 202601: 4.0, 202509: 5.0, 202508: 7.0})
    assert D.fuel_paid(fuel, 202601, "21AP") == 3.5 and D.fuel_paid(fuel, 202601, "2290") == 2.0 and D.fuel_paid(fuel, 202602, "91UP") == pytest.approx((2 + 1 + 5 + 7) / 4)
