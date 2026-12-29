"""Ten tickets worked out by hand, and the real files' own counts where they are on this machine."""
import json

import duckdb
import pandas as pd
import pytest

from fares import config, tables

# airline, amount, tax, cred, window, airports, second airline, stop
TICKETS = [
    ("DL", 200.00, 30, 1, "21AP", ("ATL", "BOS", None), None, None),      # one way, $200
    ("DL", 500.00, 60, 1, "21AP", ("BOS", "ATL", "BOS"), "DL", None),     # round trip the other way, $250 each way
    ("DL", 300.00, 40, 1, "2290", ("ATL", "BOS", "ATL"), "DL", None),     # round trip, $150 each way
    ("HA", 120.00, 20, 1, "2290", ("HNL", "OGG", None), None, None),      # Hawaiian counts as Alaska
    ("AS", 180.00, 20, 1, "2290", ("OGG", "HNL", None), None, None),
    ("DL", 11.20, 11.20, 1, "21AP", ("ATL", "BOS", "ATL"), "DL", None),   # an award ticket: $5.60 each way
    ("DL", 40.00, 40.00, 1, "21AP", ("ATL", "BOS", None), None, None),    # all of it is tax
    ("DL", 2400.0, 90, 0, "21AP", ("ATL", "BOS", None), None, None),      # marked in DollarCred
    ("DL", 420.00, 60, 1, "21AP", ("ATL", "BOS", "ATL"), "B6", None),     # two airlines
    ("DL", 260.00, 30, 1, "21AP", ("ATL", "BOS", None), None, "CLT"),     # stops on the way
    ("DL", 380.00, 60, 1, "21AP", ("ATL", "BOS", "MIA"), "DL", None),     # goes on to a third city
    ("LF", 90.00, 20, 1, "21UP", ("ATL", "BOS", None), None, None),       # a window nobody can explain
    ("DL", None, None, 1, "21AP", ("ATL", "BOS", None), None, None),      # no amount
]


@pytest.fixture(scope="module")
def built(tmp_path_factory):
    rows = [dict(RpYear=2026, RpMonth=9, CouponSeg=1 if t[5][2] is None else 2, TotalAmt=t[1], TaxAmt=t[2], DollarCred=t[3], NumPax=1, PurWinGrp=t[4], Apt_1=t[5][0], Apt_2=t[5][1], Apt_3=t[5][2],
                 MktCarrier_1=t[0], MktCarrier_2=t[6], ViaApt_1=t[7], ViaApt_2=None, Coupon_SegDist_1=946) for t in TICKETS]
    df = pd.DataFrame(rows).astype({"RpYear": "int16", "RpMonth": "int8", "CouponSeg": "int8", "NumPax": "int32", "ViaApt_2": "string", "MktCarrier_2": "string"})
    p = tmp_path_factory.mktemp("t") / "ten.parquet"
    df.to_parquet(p, index=False)
    fares, counts = tables.build(p, duckdb.connect())
    return fares.set_index(["airline", "a", "b", "win"]), counts.set_index("why").tickets


def test_one_way_and_half_of_a_round_trip_in_either_direction(built):
    g = built[0].loc["DL", "ATL", "BOS", "21AP"]
    assert (g.pax, g.fare, g.one_way, g.p50) == (2, 225.0, 0.5, 225.0)
    assert built[0].loc["DL", "ATL", "BOS", "2290"].fare == 150.0


def test_hawaiian_and_alaska_are_one_airline(built):
    g = built[0].loc["AS", "HNL", "OGG", "2290"]
    assert (g.pax, g.fare) == (2, 150.0) and "HA" not in built[0].index.get_level_values(0)


def test_every_ticket_is_kept_or_has_a_reason(built):
    assert built[1].sum() == len(TICKETS) and built[1]["kept"] == 5
    assert dict(built[1].drop("kept")) == {"under $15 each way": 1, "tax is the whole price": 1, "marked in DollarCred": 1, "a stop on the way": 1, "no amount": 1,
                                           "more than a one-way or a round trip on one airline": 2, "an unknown booking window": 1}


def test_the_clean_table_drops_near_zero_fares_and_joins_a_renamed_airport(tmp_path):
    row = dict(RpYear=2026, RpMonth=9, CouponSeg=1, DollarCred=1, NumPax=1, PurWinGrp="21AP", Apt_3=None, MktCarrier_1="F9", MktCarrier_2=None, ViaApt_1=None, ViaApt_2=None, Coupon_SegDist_1=946)
    rows = [row | t for t in (dict(TotalAmt=15.41, TaxAmt=15.40, Apt_1="ATL", Apt_2="PBI"),           # a flight pass: a cent and the tax
                              dict(TotalAmt=100.0, TaxAmt=21.0, Apt_1="ATL", Apt_2="PBI"), dict(TotalAmt=200.0, TaxAmt=28.0, Apt_1="DJT", Apt_2="ATL"),
                              dict(TotalAmt=30.8, TaxAmt=30.8, Apt_1="ATL", Apt_2="DJT", MktCarrier_1="DL"))]      # no fare at all, just the tax
    df = pd.DataFrame(rows).astype({"RpYear": "int16", "RpMonth": "int8", "CouponSeg": "int8", "NumPax": "int32"} | {c: "string" for c in ("Apt_3", "MktCarrier_2", "ViaApt_1", "ViaApt_2")})
    df.to_parquet(tmp_path / "t.parquet", index=False)
    con = duckdb.connect()
    first, _ = tables.build(tmp_path / "t.parquet", con)
    assert sorted(zip(first.b, first.pax)) == [("DJT", 1), ("PBI", 2)]                 # the version saved forecasts are graded on is unchanged
    clean, counts = tables.build(tmp_path / "t.parquet", con, clean=True)
    assert len(clean) == 1 and (clean.b[0], clean.pax[0], clean.fare[0]) == ("DJT", 2, 150.0)
    assert dict(zip(counts.why, counts.tickets)) == {"kept": 2, "a near-zero fare": 2}
    zeros = con.execute(tables.ZEROS).fetchdf()
    assert dict(zip(zeros.airline, zeros.exactly_zero)) == {"F9": False, "DL": True} and zeros.pax.sum() == 2
    flows = con.execute(tables.FLOWS).fetchdf()
    assert sorted(flows.origin) == ["ATL", "DJT"] and flows.dollars.sum() == 300


# The rows in each release, counted from the file itself. For September 2026 the CSV in the same zip gave the same count.
ROWS = {"202507.REL15": 14_653_099, "202508.REL16": 13_703_239, "202509.REL17": 12_022_697, "202607.REL01": 14_292_653, "202608.REL02": 12_604_064, "202609.REL01": 12_037_388}


@pytest.mark.data
def test_the_real_files_have_the_rows_they_should():
    here = {p.name[12:24]: p for p in config.RAW.glob("*.parquet")}
    if not set(ROWS) <= set(here):
        pytest.skip("the ticket files are not on this machine")
    for k, n in ROWS.items():
        c = pd.read_parquet(next((config.TABLES / "counts").glob(f"{k}.*.parquet")))
        assert c.tickets.sum() == n == duckdb.connect().execute(f"select count(*) from read_parquet('{here[k].as_posix()}')").fetchone()[0]


@pytest.mark.data
def test_the_first_looks_table_comes_out_again():
    """Late buyers against early buyers in September 2026, seen before the plan: routes, early fare, late fare."""
    path = config.TABLES / "fares" / "202609.REL01.15DEC2026.parquet"
    if not path.exists():
        pytest.skip("the fares table is not on this machine")
    d = pd.read_parquet(path)
    seen = {"WN": (736, 177, 315), "B6": (166, 202, 326), "DL": (638, 258, 398), "AS": (269, 215, 327), "UA": (581, 248, 367), "F9": (259, 91, 132), "MX": (270, 103, 151),
            "AA": (760, 253, 363), "G4": (327, 117, 74)}
    for airline, (routes, early, late) in seen.items():
        t = d[d.airline == airline].pivot(index=["a", "b"], columns="win", values=["pax", "fare"])
        t = t[(t["pax"]["2290"] >= 50) & (t["pax"]["21AP"] >= 50)]
        w = t["pax"]["2290"] + t["pax"]["21AP"]
        assert abs(len(t) / routes - 1) < 0.07
        assert (t["fare"]["2290"] * w).sum() / w.sum() == pytest.approx(early, rel=0.025)
        assert (t["fare"]["21AP"] * w).sum() / w.sum() == pytest.approx(late, rel=0.025)


def test_the_release_records_are_complete():
    for p in config.RELEASES.glob("DB1C*.json"):
        r = json.loads(p.read_text(encoding="utf-8"))
        assert len(r["parquet_sha256"]) == 64 and r["downloaded_bytes"] < r["zip_bytes"] / 2
