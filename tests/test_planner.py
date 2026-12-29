"""The planner against sums done by hand, noise with a known size, and tests run on made-up routes."""
import numpy as np
import pandas as pd
import pytest

from fares import planner as P
from fares.demand import shift


def test_by_hand_when_weeks_are_independent():
    """Weekly noise of 10%, nothing carried over. Four weeks against four: 0.01/4 + 0.01/4 = 0.005 a route."""
    assert P.split_variance(4, 0.01, 0.0, 0.0) == pytest.approx(0.005) and P.switch_variance(4, 0.01, 0.0, 0.0) == pytest.approx(0.01)
    # a 5% change: 4 * 0.005 * (2.8016 / 0.05)^2 = 62.8, so 64 routes, and the switchback needs half the variance of that
    assert P.routes_needed("split", 4, 0.05, 0.01, 0.0, 0.0) == 64 and P.routes_needed("switch", 4, 0.05, 0.01, 0.0, 0.0) == 32
    assert P.smallest("split", 64, 4, 0.01, 0.0, 0.0) == pytest.approx(P.NEED * (4 * 0.005 / 64) ** 0.5) and P.smallest("split", 64, 4, 0.01, 0.0, 0.0) < 0.05


def test_the_weekly_fit_gives_back_the_noise_it_was_made_from():
    for carry in P.CARRY.values():
        v = {}
        for k in P.APART:
            n = P.WEEKS * (k + 1)
            c = np.r_[-np.ones(4) / 4, np.zeros(n - 8), np.ones(4) / 4]
            v[k] = float(c @ P.covariance(n, 0.04, 0.003, carry) @ c)
        assert P.fit_weeks(v, carry) == pytest.approx((0.04, 0.003))


def test_the_noise_leaves_out_what_the_sample_adds():
    rng, rows = np.random.default_rng(1), []
    for i in range(400):
        for k in range(15):
            true = 2000 * np.exp(rng.normal(0, 0.05))
            rows.append((shift(202507, k), "AA", f"A{i:03d}", "ZZZ", "21AP", rng.binomial(int(true), P.SAMPLE), 200.0, 0.0))
    d = P.by_route(pd.DataFrame(rows, columns=["month", "airline", "a", "b", "win", "pax", "fare", "sd"]))
    v = P.spreads(d, "passengers")
    assert v[1] == pytest.approx(2 * 0.05 ** 2, rel=0.10) and v[6] == pytest.approx(v[1], rel=0.12)


def test_a_planned_test_finds_the_change_about_80_percent_of_the_time():
    rng, comes, drift, carry, effect, weeks = np.random.default_rng(2), 0.02, 0.0005, 0.5, 0.04, 8
    for design in ("split", "switch"):
        n = P.routes_needed(design, weeks, effect, comes, drift, carry)
        length = 2 * weeks if design == "split" else weeks
        noise = rng.multivariate_normal(np.zeros(length), P.covariance(length, comes, drift, carry), (1500, n))
        side = np.arange(n) % 2 == 0
        if design == "split":
            change = noise[:, :, weeks:].mean(axis=2) - noise[:, :, :weeks].mean(axis=2)
            got = change[:, side].mean(axis=1) - change[:, ~side].mean(axis=1) - effect
        else:
            on = (np.arange(weeks) % 2 == 0)[None, :] == side[:, None]
            got = (np.where(on, 1, -1) * noise).sum(axis=2).mean(axis=1) * 2 / weeks - effect
        se = effect / P.NEED
        assert 0.76 < (np.abs(got) > 1.96 * se * (P.smallest(design, n, weeks, comes, drift, carry) / effect)).mean() < 0.85, design
