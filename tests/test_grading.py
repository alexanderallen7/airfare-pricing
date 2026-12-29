"""Grading: worked out by hand on four groups, first grades are kept, and a rehearsal gives the test's own score."""
import json

import pandas as pd
import pytest

from fares import bts, config, grading, saved, tables


def forecast():
    rows = [("DL", "ATL", "BOS", "0-21 days", 100, 180.0, 190.0, 220.0, 200.0, 240.0), ("DL", "ATL", "BOS", "22-90 days", 100, 100.0, 100.0, 90.0, 80.0, 99.0),
            ("WN", "DAL", "HOU", "0-21 days", 100, 150.0, 150.0, 150.0, 140.0, 160.0), ("WN", "DAL", "HOU", "22-90 days", 100, 150.0, 150.0, 150.0, 140.0, 160.0)]
    d = pd.DataFrame(rows, columns=["airline", "airport_1", "airport_2", "booking_window", "passengers_last_month", "fare_last_month", "rule_last_month_moved", "forecast", "low", "high"])
    return d.assign(month=202610, other_steady=d.forecast, other_trees=d.forecast, other_blend=d.forecast)[saved.COLUMNS]


def fares(scale=1.0):
    rows = [("DL", "ATL", "BOS", "21AP", 300, 200.0 * scale), ("DL", "ATL", "BOS", "2290", 100, 100.0 * scale), ("WN", "DAL", "HOU", "21AP", 49, 999.0)]
    return pd.DataFrame(rows, columns=["airline", "a", "b", "win", "pax", "fare"]).assign(month=202610)


def test_a_grade_worked_out_by_hand():
    s = grading.score(forecast(), fares())
    assert (s["forecasts"], s["graded"], s["too_few_passengers"], s["not_flown"]) == (4, 2, 1, 1)
    assert s["miss"]["forecast"] == pytest.approx((300 * 0.10 + 100 * 0.10) / 400)
    assert s["miss"]["fare_last_month"] == pytest.approx((300 * 0.10 + 0) / 400)
    assert s["miss"]["rule_last_month_moved"] == pytest.approx((300 * 0.05) / 400)
    assert s["signed"] == pytest.approx((300 * 0.10 - 100 * 0.10) / 400) and s["dollars"] == pytest.approx((300 * 20 + 100 * 10) / 400)
    assert s["ranges_held"] == 0.5                                 # $200 is inside 200 to 240, and $100 is outside 80 to 99


def test_the_first_grade_is_kept_when_a_month_is_reissued(tmp_path, monkeypatch):
    names = ["DB1C.PUBLIC.202610.REL01.15JAN2027.zip", "DB1C.PUBLIC.202610.REL02.20FEB2027.zip"]
    for k, v in (("FORECASTS", tmp_path / "f"), ("RELEASES", tmp_path / "r"), ("TABLES", tmp_path / "t")):
        monkeypatch.setattr(config, k, v)
    monkeypatch.setattr(grading, "GRADES", tmp_path / "g")
    csv = tmp_path / "f" / "x" / "forecast.csv"
    config.save_text(csv, forecast().to_csv(index=False, lineterminator="\n"))
    config.save_text(csv.with_name("record.json"), json.dumps({"sha256": saved.sha256(csv)}))
    entry = {"name": "x", "month": 202610, "table": "clean"}
    assert grading.grade_one(entry) is None                        # nothing to grade yet
    for name, scale in zip(names, (1.0, 1.1)):
        config.save_text(config.RELEASES / name.replace(".zip", ".json"), json.dumps({"file": name}))
        for p in tables.paths(bts.parse_name(name), True):
            p.parent.mkdir(parents=True, exist_ok=True)
            fares(scale).to_parquet(p)
        g = grading.grade_one(entry)
    assert g["first_release"]["release"] == 1 and g["latest_release"]["release"] == 2
    assert g["first_release"]["miss"]["forecast"] == pytest.approx(0.10) and g["latest_release"]["miss"]["forecast"] != pytest.approx(0.10)
    csv.write_text(csv.read_text().replace("220.0", "200.0"))
    with pytest.raises(ValueError, match="no longer matches"):
        grading.grade_one(entry)


def test_superseding_a_forecast_keeps_both_in_the_index(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "FORECASTS", tmp_path)
    saved.enter("2026-10", 202610, "first", "a")
    saved.enter("2026-10-clean", 202610, "clean", "b")
    a, b = saved.index()
    assert (a["status"], a["replaced_by"], b["status"]) == ("superseded", "2026-10-clean", "main") and saved.main_for(202610)["name"] == "2026-10-clean"


def test_every_saved_forecast_is_in_the_index_with_one_main_for_each_month():
    e = saved.index()
    assert {x["name"] for x in e} == {p.parent.name for p in config.FORECASTS.glob("*/record.json")}
    assert all(sum(y["month"] == x["month"] and y["status"] == "main" for y in e) == 1 for x in e)
