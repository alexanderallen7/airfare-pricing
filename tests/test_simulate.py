"""The simulator against cases with a known answer, and its random flights against its own exact averages."""
import numpy as np
import pytest

from fares import simulate as S


def flight(**k):
    d = dict(seats=30, fares=(200.0, 200.0, 300.0), buyers=(4.0, 12.0, 12.0), sensitivity=(1.3, 0.9))
    return S.Flight(**(d | k))


def test_one_seat_one_day_worked_out_by_hand():
    """One seat, one day, two fares. At $100, 1 - e^-1 of flights sell it: $63.21. At $300, 1 - e^-0.5: $118.04."""
    f = flight(seats=1, grid=np.array([100.0, 300.0]), days=(1, 0, 0), levels=((1.0, 1.0),), fares=(100.0, 1.0, 1.0), sensitivity=(np.log(2) / 2, 1.0), buyers=(1.0, 0.0, 0.0))
    assert f.shoppers(0) * f.share(0, [100, 300]) == pytest.approx([1.0, 0.5])
    f.days = (1, 1, 1)
    prices, value = S.best_by_seats(f)
    assert value == pytest.approx(300 * (1 - np.exp(-0.5))) and f.grid[prices[0, 1]] == 300
    assert S.by_window(f, (100, 100, 100))[0] == pytest.approx(100 * (1 - np.exp(-1)))


def test_the_seats_rule_matches_the_known_formula():
    """Gallego and van Ryzin (1994): with demand a * e^(-b p) and time T, n seats are worth log(sum of (a T / e)^i / i!, i to n) / b."""
    f = flight(seats=8, grid=np.arange(20.0, 1200.0, 2.0), days=(1200, 0, 0), levels=((1.0, 1.0),), fares=(200.0, 200.0, 200.0), sensitivity=(1.0, 1.0), buyers=(10.0, 0.0, 0.0))
    top, term = 0.0, 1.0
    for i in range(9):
        top += term
        term *= f.shoppers(0) / np.e / (i + 1)
    f.days = (1200, 1, 1)
    assert S.best_by_seats(f)[1] == pytest.approx(200 * np.log(top), rel=2e-3)


def test_seats_sold_is_capped_and_right():
    assert S.seats_sold(3.0, 200) == pytest.approx(3.0) and S.seats_sold(500.0, 20) == pytest.approx(20.0)
    assert S.seats_sold(1.0, 1) == pytest.approx(1 - np.exp(-1))


def test_the_ladder_search_finds_the_best_of_every_ladder():
    f = flight(grid=np.arange(60.0, 601.0, 60.0))
    every = {(a, b, c): S.by_window(f, (a, b, c))[0] for a in f.grid for b in f.grid for c in f.grid if a <= b <= c}
    assert every[S.best_ladder(f)] == pytest.approx(max(every.values()), abs=1e-9)
    assert S.by_window(f, S.best_ladder(f))[0] >= S.by_window(f, S.best_fixed(f))[0]


def test_random_flights_agree_with_the_exact_averages():
    f = flight()
    s = S.solve(f)
    got = S.play(f, {"today": S.as_table(f, f.fares), "fixed": S.as_table(f, s["fixed"]["fares"]), "ladder": S.as_table(f, s["ladder"]["fares"]), "seats": f.grid[s["seats"]["prices"]]}, 6000)
    for r in S.RULES:
        x = got["revenue"][r]
        assert abs(x.mean() - s[r]["revenue"]) < 4 * x.std() / len(x) ** 0.5, r
        assert got["seats"][r].max() <= f.seats and abs(got["seats"][r].mean() - s[r]["seats"]) < 0.3


def test_the_buyers_are_set_to_fill_the_plane_as_full_as_asked():
    b = S.set_buyers(128, (220.0, 200.0, 280.0), (0.1, 0.43, 0.47), (1.3, 0.9), 0.794)
    f = S.Flight(128, (220.0, 200.0, 280.0), b, (1.3, 0.9))
    assert S.by_window(f, f.fares)[1] == pytest.approx(0.794 * 128, abs=1e-6) and b[2] / sum(b) == pytest.approx(0.47)
