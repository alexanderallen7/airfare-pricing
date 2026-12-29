"""The simulator and planner that run in the browser give the same numbers as Python."""
import json
import shutil
import subprocess

import numpy as np
import pytest

from fares import config, planner, report, simulate as S


@pytest.fixture(scope="module")
def browser():
    if not shutil.which("node"):
        pytest.skip("needs Node")
    r = subprocess.run(["node", str(config.ROOT / "tests" / "browser.mjs")], capture_output=True, text=True, timeout=300)
    assert r.returncode == 0, r.stderr
    return json.loads(r.stdout)


def test_the_simulator_matches(browser):
    saved = json.loads(report.SIMULATION.read_text(encoding="utf-8"))
    u = S.Draws(5, 20261228)
    assert browser["draws"] == [u.next(np.array([3]))[0] for _ in range(3)]
    for case, want in saved["cases"].items():
        got = browser["sim"][case]
        assert got["buyers"] == pytest.approx(want["buyers"], rel=1e-9) and got["prices_sum"] == want["prices_sum"]
        for rule in S.RULES:
            g, w = got["rules"][rule], want["rules"][rule]
            assert g["fares"] == w["fares"] and g["revenue"] == pytest.approx(w["revenue"], rel=1e-9) and g["seats"] == pytest.approx(w["seats"], rel=1e-9)


def test_the_same_random_flights(browser):
    saved = json.loads(report.SIMULATION.read_text(encoding="utf-8"))
    want = saved["cases"]["middle"]
    f = S.Flight(saved["seats"], tuple(saved["fares"]), tuple(want["buyers"]), tuple(want["sensitivity"]))
    prices, _ = S.best_by_seats(f)
    mine = S.play(f, {"today": S.as_table(f, f.fares), "fixed": S.as_table(f, want["rules"]["fixed"]["fares"]), "ladder": S.as_table(f, want["rules"]["ladder"]["fares"]), "seats": f.grid[prices]}, 300)
    for rule in S.RULES:
        got = browser["sim"]["middle"]["rules"][rule]
        assert got["flights"] == mine["revenue"][rule].tolist() and got["sold"] == mine["seats"][rule].tolist()


def test_the_planner_matches(browser):
    saved = json.loads(report.PLANNER.read_text(encoding="utf-8"))
    for a, x in saved["airlines"].items():
        drop = x["sensitivity"]["middle"] * saved["example"]["dollars"] / x["fare"]
        for key, (routes, least) in browser["plan"][a].items():
            carry, design, weeks = key.split()
            rho = saved["carry"][carry]
            assert routes == planner.routes_needed(design, int(weeks), drop, *x["noise"]["passengers"][carry], rho), (a, key)
            assert least == pytest.approx(planner.smallest(design, x["routes"], int(weeks), *x["noise"]["revenue"][carry], rho), rel=1e-9)
        assert browser["plan"][a]["half split 12"][0] == x["example"]["split"] and browser["plan"][a]["half switch 12"][0] == x["example"]["switch"]
