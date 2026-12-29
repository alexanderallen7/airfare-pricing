"""The monthly job: finding a file by its name, keeping a record as it was, reading the indexes and stopping when something is missing."""
import datetime as dt
import json

import pandas as pd
import pytest

from fares import bts, config, outside, update


class Server:
    """Answers like the file server: 200 for a file that is there, 404 for one that isn't."""

    def __init__(self, there, other=404):
        self.there, self.other, self.headers, self.asked = there, other, {}, []

    def head(self, url, timeout):
        name = url.rsplit("/", 1)[1]
        self.asked.append(name)
        return type("R", (), {"status_code": 200 if name in self.there else self.other})()


def test_a_new_file_is_found_by_its_name():
    s = Server({"DB1C.PUBLIC.202610.REL02.19JAN2027.zip", "DB1C.PUBLIC.202610.REL01.15JAN2027.zip"})
    found = bts.look(202610, dt.date(2027, 1, 20), session=s)
    assert [(r.number, r.date) for r in found] == [(1, "2027-01-15"), (2, "2027-01-19")]
    assert bts.look(202610, dt.date(2027, 1, 14), session=s) == []
    with pytest.raises(RuntimeError, match="503"):
        bts.look(202610, dt.date(2027, 1, 20), session=Server(set(), 503))


def test_every_file_so_far_has_a_name_the_search_would_try():
    """Each month's first file on record, looked for on the day it was posted."""
    for p in sorted(config.RELEASES.glob("DB1C*.REL0[1-4].*.json")):
        r = bts.parse_name(json.loads(p.read_text(encoding="utf-8"))["file"])
        assert r.file in bts.names(r.month, dt.date.fromisoformat(r.date))


def test_the_search_waits_for_a_month_to_be_over_and_widens_when_a_file_is_late(monkeypatch):
    days = []
    monkeypatch.setattr(bts, "look", lambda month, today, d: days.append(d) or [])
    assert update.find(202610, dt.date(2026, 11, 30)) == [] and days == []
    update.find(202610, dt.date(2026, 12, 28))
    update.find(202610, dt.date(2027, 2, 14))
    assert days == [update.LATE, 30 + update.LATE]


def test_the_indexes_are_updated_and_only_what_changed_gets_a_new_date(tmp_path, monkeypatch):
    path = tmp_path / "s.csv"
    path.write_text("series,month,value,preliminary,read\nfuel,202609,3.5,False,2026-12-28\ncpi,202611,300.0,False,2026-12-28\nppi,202610,491.0,True,2026-12-28\nppi,202611,492.0,True,2026-12-28\n")
    monkeypatch.setattr(outside, "SERIES", path)
    new = {"cpi": [("cpi", 202611, 300.0, False), ("cpi", 202612, 301.0, False)], "ppi": [("ppi", 202610, 490.5, True), ("ppi", 202611, 492.0, True)]}
    monkeypatch.setattr(outside, "fetch_index", lambda n, a, b: pd.DataFrame(new[n], columns=["series", "month", "value", "preliminary"]))
    assert outside.refresh_series(2024, 2026, dt.date(2027, 1, 15))
    d = outside.series().set_index(["series", "month"])
    assert d.value.to_dict() == {("fuel", 202609): 3.5, ("cpi", 202611): 300.0, ("cpi", 202612): 301.0, ("ppi", 202610): 490.5, ("ppi", 202611): 492.0}
    assert d.read[("ppi", 202610)] == d.read[("cpi", 202612)] == "2027-01-15" and d.read[("ppi", 202611)] == "2026-12-28"
    before = path.read_bytes()
    assert not outside.refresh_series(2024, 2026, dt.date(2027, 1, 16)) and path.read_bytes() == before


def test_a_forecast_waits_for_its_indexes_and_flight_counts(monkeypatch):
    index = pd.DataFrame({"cpi": [300.0, 301.0], "ppi": [490.0, None], "fuel": [3.5, None]}, index=[202610, 202611])
    flights = pd.DataFrame({"month": [202509, 202510, 202609], "seats": [100.0, 100.0, 100.0]})
    monkeypatch.setattr(outside, "refresh_series", lambda *a: False)
    monkeypatch.setattr(outside, "wide", lambda: index)
    monkeypatch.setattr(outside, "t100", lambda first, last, again=False: flights)
    today = dt.date(2027, 1, 15)
    assert "ppi for November 2026" in update.inputs_ready(202611, today)
    index.loc[202611, "ppi"] = 491.0
    assert "flight counts for October 2026" in update.inputs_ready(202611, today)
    flights.loc[3] = [202610, 60.0]                                 # a month that is only partly in
    assert "flight counts for October 2026" in update.inputs_ready(202611, today)
    flights.loc[4] = [202610, 38.0]
    assert update.inputs_ready(202611, today) == ""
