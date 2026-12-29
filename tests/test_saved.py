"""A saved forecast can be checked, can't be changed by the code, and can't be made after the fact."""
import json

import pandas as pd
import pytest

from fares import config, results, saved
from fares import models as Q
from tests.made_up import world


@pytest.fixture(scope="module")
def made(tmp_path_factory):
    root = tmp_path_factory.mktemp("s")
    old = config.FORECASTS, saved.tables.on_record
    config.FORECASTS, saved.tables.on_record = root, lambda: {}
    known = world()
    past = Q.walk(known, [202608, 202609])
    record = saved.write(known, 202610, past, "regression", {}, "2027-01-15")
    yield known, past, record, root
    config.FORECASTS, saved.tables.on_record = old


def test_the_record_matches_the_file(made):
    f = pd.read_csv(made[3] / "2026-10" / "forecast.csv")
    assert list(f.columns) == saved.COLUMNS and len(f) == made[2]["groups"] and saved.check("2026-10")
    assert (f.low < f.forecast).all() and (f.forecast < f.high).all() and (f.passengers_last_month >= 100).all()
    assert b"\r" not in (made[3] / "2026-10" / "forecast.csv").read_bytes()


def test_a_changed_forecast_is_noticed(made):
    p = made[3] / "2026-10" / "forecast.csv"
    b = p.read_bytes()
    p.write_bytes(b.replace(b"0-21 days", b"0-22 days", 1))
    assert not saved.check("2026-10")
    p.write_bytes(b)
    assert saved.check("2026-10")


def test_a_forecast_is_never_written_twice_or_late(made):
    known, past = made[0], made[1]
    with pytest.raises(FileExistsError):
        saved.write(known, 202610, past, "regression", {}, "")
    with pytest.raises(ValueError, match="already here"):
        saved.write(known, 202609, past, "regression", {}, "")
    with pytest.raises(ValueError, match="missing"):
        saved.write(known, 202611, past, "regression", {}, "")


def test_the_committed_forecasts_match_their_records():
    for p in config.ROOT.glob("forecasts/*/record.json"):
        r = json.loads(p.read_text(encoding="utf-8"))
        assert saved.sha256(p.parent / "forecast.csv") == r["sha256"], p.parent.name


def test_a_page_can_only_print_registered_numbers(tmp_path):
    r = results.Results(tmp_path / "r.json")
    r.add("a.b", 0.0886, results.fmt_pct(0.0886, 2), "x")
    assert results.fill("It missed by {{ a.b }}.", r) == "It missed by 8.86%."
    with pytest.raises(KeyError):
        results.fill("{{ a.c }}", r)
    with pytest.raises(ValueError):
        r.add("a.b", 0.1, "10%", "x")
    with pytest.raises(ValueError):
        r.add("a.d", float("nan"), "nan", "x")


def test_rounding_goes_the_way_a_browser_goes():
    assert results.fmt_pct(0.125, 0) == "13%" and results.fmt_usd(-0.004, 2) == "$0.00" and results.fmt_signed(0.0225) == "+2.3%" and results.fmt_int(1234567) == "1,234,567"
