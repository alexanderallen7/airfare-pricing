"""The queries in sql/: right on tickets worked out by hand, and the same as the registry on the real ones."""
import numpy as np
import pandas as pd
import pytest

from fares import config, queries, tables
from fares.results import Results
from tests.test_tables import TICKETS

LATE, MIDDLE = "21AP", "2290"
SMALL = {"RpYear": "int16", "RpMonth": "int8", "CouponSeg": "int8", "NumPax": "int32", "ViaApt_2": "string", "MktCarrier_2": "string"}
MONTHS = [202507 + i for i in range(6)] + [202601 + i for i in range(9)]


def tickets() -> pd.DataFrame:
    rows = [dict(RpYear=2026, RpMonth=9, CouponSeg=1 if t[5][2] is None else 2, TotalAmt=t[1], TaxAmt=t[2], DollarCred=t[3], NumPax=1, PurWinGrp=t[4], Apt_1=t[5][0], Apt_2=t[5][1], Apt_3=t[5][2],
                 MktCarrier_1=t[0], MktCarrier_2=t[6], ViaApt_1=t[7], ViaApt_2=None) for t in TICKETS]
    return pd.DataFrame(rows).astype(SMALL)


def fares(*rows) -> pd.DataFrame:
    return pd.DataFrame(rows, columns=["month", "airline", "a", "b", "win", "pax", "fare"])


@pytest.fixture
def ask(tmp_path):
    """Run one query on made-up files. A file that isn't given is empty."""
    empty = {"tickets": tickets(), "fares": fares((202609, "DL", "ATL", "BOS", LATE, 1, 1.0)), "normal_fares": fares((202609, "DL", "ATL", "BOS", LATE, 1, 1.0)).assign(trees=1.0),
             "forecasts": pd.DataFrame([(202609, "DL", "ATL", "BOS", LATE, 1.0, 1.0, 1.0)], columns=["month", "airline", "a", "b", "win", "regression", "last_month", "moved"]),
             "flights": pd.DataFrame([(202401, "ATL", "BOS", "DL", 1.0, 1.0)], columns=["month", "a", "b", "operator", "flights", "seats"]),
             "sellers": pd.DataFrame([(202507, "ATL", "BOS", "DL", "DL")], columns=["month", "a", "b", "operator", "airline"])}

    def run(name: str, **given) -> pd.DataFrame:
        where = {}
        for k, d in (empty | given).items():
            d.to_parquet(tmp_path / f"{k}.parquet", index=False)
            where[k] = [tmp_path / f"{k}.parquet"]
        return queries.run(queries.ready(where), name)
    return run


def test_every_query_is_run_and_listed():
    on_disk = {p.stem for p in queries.FOLDER.glob("*.sql")} - {"setup"}
    page = (queries.FOLDER / "README.md").read_text(encoding="utf-8")
    assert on_disk == set(queries.NAMES) and all(f"({n}.sql)" in page for n in on_disk)


def test_the_fares_table(ask):
    d = ask("fares_table").set_index(["airline", "airport_1", "airport_2", "bought"])
    late, early, islands = d.loc["DL", "ATL", "BOS", "0 to 21 days"], d.loc["DL", "ATL", "BOS", "22 to 90 days"], d.loc["AS", "HNL", "OGG", "22 to 90 days"]
    assert (late.passengers, late.average_fare, late.one_way_share) == (2, 225.0, 0.5)
    assert (early.passengers, early.average_fare) == (1, 150.0) and (islands.passengers, islands.average_fare) == (2, 150.0)
    assert len(d) == 3


def test_late_against_early(ask):
    f = fares((202609, "DL", "ATL", "BOS", LATE, 100, 300.0), (202609, "DL", "ATL", "BOS", MIDDLE, 60, 200.0), (202609, "DL", "ATL", "DTW", LATE, 300, 90.0), (202609, "DL", "ATL", "DTW", MIDDLE, 50, 100.0),
              (202608, "DL", "ATL", "DTW", LATE, 49, 900.0), (202608, "DL", "ATL", "DTW", MIDDLE, 500, 100.0))                                    # 49 tickets is too few
    x = ask("late_against_early", fares=f).iloc[0]
    assert (x.airline, x.routes_and_months, x.share_where_late_was_cheaper) == ("Delta", 2, 0.5)
    assert x.late_buyers_paid_more == pytest.approx(57_000 / 50_000 - 1)


def test_review_by_dollars(ask):
    plain = [(202608, "DL", "ATL", f"P{i:02d}", LATE, 200, 100.0 + i / 10) for i in range(50)]
    n = fares(*plain, (202607, "DL", "ATL", "BIG", LATE, 100, 300.0), (202609, "DL", "ATL", "BIG", MIDDLE, 100, 200.0), (202608, "DL", "ATL", "FEW", LATE, 199, 900.0), (202608, "XP", "ATL", "BIG", LATE, 900, 900.0))
    d = ask("review_by_dollars", normal_fares=n.assign(trees=100.0))
    assert len(d) == 51 and set(d.airline) == {"Delta"} and "FEW" not in set(d.airport_2)                   # one airline has too few routes, and one route too few tickets
    top = d.iloc[0]
    assert (top.place, top.airport_2, top.fare, top.normal_fare, top.gap, top.dollars_from_normal) == (1, "BIG", 250.0, 100.0, 1.5, 75_000.0)
    assert d.iloc[1].airport_2 == "P49"


def test_routes_entered_or_left(ask):
    def on(airline, b, months, pax=100):
        return [(m, airline, "ATL", b, LATE, pax, 100.0) for m in months]
    f = fares(*on("DL", "ALL", MONTHS), *on("DL", "NEW", MONTHS[5:]), *on("DL", "SKI", MONTHS[5:9]), *on("DL", "JET", MONTHS[5:]), *on("DL", "BYE", MONTHS[:6]), *on("DL", "SUN", MONTHS[:4]),
              *on("NK", "NEW", MONTHS[5:]), *on("DL", "GAP", [m for m in MONTHS if m != 202601]), *on("DL", "LOW", MONTHS[5:], pax=99))
    flown = pd.DataFrame([(202412, "ATL", "SKI", "DL", 9.0, 900.0), (202501, "ATL", "JET", "OO", 9.0, 900.0), (202412, "ATL", "NEW", "WN", 9.0, 900.0), (202502, "ATL", "BYE", "DL", 9.0, 900.0)],
                         columns=["month", "a", "b", "operator", "flights", "seats"])
    sold = pd.DataFrame([(202512, "ATL", "JET", "OO", "DL")], columns=["month", "a", "b", "operator", "airline"])
    d = ask("routes_entered_or_left", fares=f, flights=flown, sellers=sold)
    got = {(x.airport_2, x.month): (x.what, x.kind) for x in d.itertuples()}
    assert got == {("NEW", 202512): ("entered", "new"), ("SKI", 202512): ("entered", "back for the season"), ("SKI", 202604): ("left", "gone for the season"), ("JET", 202512): ("entered", "back for the season"),
                   ("BYE", 202601): ("left", "for good"), ("SUN", 202511): ("left", "gone for the season")}


def test_grade_a_forecast(ask):
    f = fares((202608, "DL", "ATL", "BOS", LATE, 100, 200.0), (202608, "DL", "ATL", "DTW", LATE, 300, 100.0), (202609, "DL", "ATL", "BOS", LATE, 100, 100.0), (202609, "DL", "ATL", "DTW", LATE, 49, 100.0))
    c = pd.DataFrame([(202608, "DL", "ATL", "BOS", LATE, 220.0, 240.0, np.nan), (202608, "DL", "ATL", "DTW", LATE, 98.0, 90.0, 100.0), (202609, "DL", "ATL", "BOS", LATE, 100.0, 150.0, 120.0), (202609, "DL", "ATL", "DTW", LATE, 1.0, 1.0, 1.0)],
                     columns=["month", "airline", "a", "b", "win", "regression", "last_month", "moved"])
    d = ask("grade_a_forecast", fares=f, forecasts=c).set_index("period")
    both = (100 * 0.1 + 300 * 0.02) / 500
    assert list(d.index) == ["202608", "202609", "August and September", "all nine months"] and list(d.fares_graded) == [2, 1, 3, 3]
    assert list(d.forecast_missed_by) == pytest.approx([(100 * 0.1 + 300 * 0.02) / 400, 0.0, both, both])
    assert list(d.last_months_fare_missed_by) == pytest.approx([(100 * 0.2 + 300 * 0.1) / 400, 0.5, *2 * [(100 * 0.2 + 300 * 0.1 + 100 * 0.5) / 500]])
    assert list(d.moved_fare_missed_by.isna()) == [True, False, True, True] and d.moved_fare_missed_by["202609"] == pytest.approx(0.2)       # blank unless every fare has a guess


def test_three_routes(ask):
    n = fares((202507, "DL", "ATL", "DTW", LATE, 100, 200.0), (202509, "DL", "ATL", "DTW", MIDDLE, 100, 100.0), (202608, "DL", "ATL", "DTW", LATE, 300, 180.0), (202608, "F9", "ATL", "DTW", LATE, 49, 50.0), (202606, "DL", "ATL", "DTW", LATE, 900, 999.0),
              (202408, "B6", "JFK", "LAX", LATE, 100, 100.0), (202608, "B6", "JFK", "LAX", LATE, 100, 120.0))
    d = ask("three_routes", normal_fares=n.assign(trees=120.0))
    assert list(d.airline) == ["Delta", "Delta", "JetBlue", "JetBlue"] and list(d.nonstop_tickets[:2]) == [500.0, 750.0] and list(d.fare[:2]) == [150.0, 180.0]
    assert d.change_in_tickets[1] == 0.5 and d.change_in_fare[1] == 30.0 and list(d.gap_from_normal[:2]) == pytest.approx([0.25, 0.5])
    assert d.change_in_tickets[2:].isna().all() and d.change_in_fare[2:].isna().all()                          # two summers apart isn't a year's change


# ---------------------------------------------------------------------------------------- on the real tickets
@pytest.fixture(scope="module")
def real():
    where = queries.files()
    if not all(p.exists() for paths in where.values() for p in paths):
        pytest.skip("needs the downloaded files")
    return queries.ready(where)


@pytest.mark.data
@pytest.mark.parametrize("name", queries.NAMES)
def test_a_query_matches_the_registry(real, name):
    d = queries.run(real, name)
    checked = queries.pairs(name, d, Results.load())
    assert len(checked) >= {"fares_table": 1, "late_against_early": 24, "review_by_dollars": 20, "routes_entered_or_left": 4, "grade_a_forecast": 25, "three_routes": 60}[name]
    assert not queries.wrong(checked)
    if name == "fares_table":                                                                             # and every one of the averages, not only the total
        t = tables.load(clean=True).sort_values(["month", "airline", "a", "b", "win"], ignore_index=True)
        assert np.array_equal(d.passengers, t.pax) and np.allclose(d.average_fare, t.fare, rtol=1e-12) and np.allclose(d.one_way_share, t.one_way, rtol=1e-12)
    if name == "review_by_dollars":
        saved = pd.read_csv(config.ROOT / "results" / "routes_by_dollars.csv")
        assert list(d.airport_1 + d.airport_2) == list(saved.airport_1 + saved.airport_2) and np.allclose(d.dollars_from_normal, saved.dollars_from_normal, atol=0.51)
