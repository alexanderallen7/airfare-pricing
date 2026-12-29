"""One clean table of nonstop fares by airline, route, booking window and month (docs/plan.md, sections 4 to 6).

One row of the ticket file is one passenger. A one-flight ticket counts at its price and a round trip on one
airline at half of it. The table keeps the spread of fares in each group next to the average, because the
forecast needs to know how noisy each average is.
"""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

from . import config
from .bts import Release, newest

WINDOWS = ("21AP", "2290", "91UP")
MIN_FARE = 15.0
SAME_AIRLINE = {"HA": "AS"}                      # Hawaiian's tickets were filed under Alaska's code from January 2026

SAME_AIRPORT = {"PBI": "DJT"}                    # Palm Beach's code changed in August 2026
NEAR_ZERO = 1.0                                  # an airline's own part under this, each way, is a pass, a companion ticket or the like

COLUMNS = ("RpYear", "RpMonth", "CouponSeg", "TotalAmt", "TaxAmt", "DollarCred", "NumPax", "PurWinGrp", "Apt_1", "Apt_2", "Apt_3",
           "MktCarrier_1", "MktCarrier_2", "ViaApt_1", "ViaApt_2", "Coupon_SegDist_1")


def _airline(column: str) -> str:
    whens = " ".join(f"when '{a}' then '{b}'" for a, b in SAME_AIRLINE.items())
    return f"case trim({column}) {whens} else trim({column}) end"


def _airport(column: str, clean: bool) -> str:
    whens = " ".join(f"when '{a}' then '{b}'" for a, b in SAME_AIRPORT.items())
    return f"case trim({column}) {whens} else trim({column}) end" if clean else f"trim({column})"


def legs_sql(source: str, clean: bool = False) -> str:
    """Every ticket with what the plan needs to keep it or leave it out. `why` is null for the ones that stay.

    The clean version (plan, amendments 11, 12 and 19) also leaves out near-zero fares and gives a renamed airport one
    code. The first October 2026 forecast keeps the first version, so it is graded on what it forecast.
    """
    blank = "coalesce(trim({0}), '') = ''"
    one = "CouponSeg = 1"
    trip = f"CouponSeg = 2 and Apt_1 = Apt_3 and {_airline('MktCarrier_1')} = {_airline('MktCarrier_2')}"
    return f"""
    select RpYear::int * 100 + RpMonth::int as month, {_airline('MktCarrier_1')} as airline,
           least({_airport('Apt_1', clean)}, {_airport('Apt_2', clean)}) as a, greatest({_airport('Apt_1', clean)}, {_airport('Apt_2', clean)}) as b,
           {_airport('Apt_1', clean)} as origin, trim(PurWinGrp) as win, NumPax as pax,
           case when {one} then TotalAmt else TotalAmt / 2 end as fare, {one} as one_way, Coupon_SegDist_1 as miles,
           TaxAmt / CouponSeg as tax,
           case when not ({one} or ({trip})) then 'more than a one-way or a round trip on one airline'
                when not ({blank.format('ViaApt_1')} and ({one} or {blank.format('ViaApt_2')})) then 'a stop on the way'
                when TotalAmt is null then 'no amount'
                when TotalAmt / CouponSeg < {MIN_FARE} then 'under $15 each way'
                when {f"(TotalAmt - TaxAmt) / CouponSeg < {NEAR_ZERO} then 'a near-zero fare'" if clean else "TotalAmt <= TaxAmt then 'tax is the whole price'"}
                when DollarCred = 0 then 'marked in DollarCred'
                when trim(PurWinGrp) not in {WINDOWS} or PurWinGrp is null then 'an unknown booking window'
           end as why
    from {source}"""


GROUPS = """
    select month, airline, a, b, win, sum(pax)::int as pax, sum(fare * pax) / sum(pax) as fare, coalesce(stddev_samp(fare), 0) as sd,
           quantile_cont(fare, 0.10) as p10, quantile_cont(fare, 0.25) as p25, median(fare) as p50, quantile_cont(fare, 0.75) as p75,
           quantile_cont(fare, 0.90) as p90, avg(one_way::int) as one_way, max(miles) as miles
    from legs where why is null group by all"""


FLOWS = """
    select month, airline, origin, case when origin = a then b else a end as dest, win, one_way, sum(pax)::int as pax, sum(fare * pax) as dollars
    from legs where why is null group by all"""


ZEROS = """
    select month, airline, fare - tax <= 0 as exactly_zero, sum(pax)::int as pax from legs where why = 'a near-zero fare' group by all"""


def build(source: Path, con=None, clean: bool = False) -> tuple[pd.DataFrame, pd.DataFrame]:
    """The fares table for one file of tickets, and the count of tickets kept and left out by reason."""
    con = con or config.connect()
    tickets = f"read_parquet('{Path(source).as_posix()}')"
    con.execute("create or replace temp view legs as " + legs_sql(tickets, clean))
    table = con.execute(GROUPS).fetchdf().sort_values(["month", "airline", "a", "b", "win"], ignore_index=True)
    counts = con.execute("select month, coalesce(why, 'kept') as why, sum(pax)::bigint as tickets, sum(fare * pax) as dollars from legs group by all").fetchdf()
    return table, counts.sort_values(["month", "tickets"], ascending=[True, False], ignore_index=True)


def paths(release: Release, clean: bool = False) -> tuple[Path, Path]:
    stem = release.file.replace(".zip", "").replace("DB1C.PUBLIC.", "")
    tail = "_clean" if clean else ""
    return config.TABLES / f"fares{tail}" / f"{stem}.parquet", config.TABLES / f"counts{tail}" / f"{stem}.parquet"


def ensure(release: Release, con=None, again: bool = False, clean: bool = False) -> None:
    """Build one release's table unless it is there. A reissued month gets a new file and the old one stays."""
    fares, counts = paths(release, clean)
    if again or not (fares.exists() and counts.exists()):
        con = con or config.connect()
        table, left = build(release.path, con, clean)
        if set(table.month) - {release.month}:
            raise ValueError(f"{release.file} holds other months: {sorted(set(table.month))}")
        for df, path in ((table, fares), (left, counts)):
            path.parent.mkdir(parents=True, exist_ok=True)
            df.to_parquet(path, index=False)
        if clean:                                   # who starts where, for how much of a route is visitors
            flows = config.TABLES / "flows" / fares.name
            flows.parent.mkdir(parents=True, exist_ok=True)
            con.execute(FLOWS).fetchdf().sort_values(["month", "airline", "origin", "dest", "win", "one_way"]).to_parquet(flows, index=False)
            zeros = config.TABLES / "zeros" / fares.name
            zeros.parent.mkdir(parents=True, exist_ok=True)
            con.execute(ZEROS).fetchdf().sort_values(["month", "airline", "exactly_zero"]).to_parquet(zeros, index=False)


def on_record() -> dict[int, Release]:
    """The newest downloaded release of each month."""
    return newest(json.loads(p.read_text(encoding="utf-8"))["file"] for p in config.RELEASES.glob("DB1C*.json"))


def load(releases: dict[int, Release] | None = None, clean: bool = False) -> pd.DataFrame:
    """The fares table over every month, one release each."""
    releases = releases or on_record()
    df = pd.concat([pd.read_parquet(paths(r, clean)[0]) for r in releases.values()], ignore_index=True)
    return df


def load_zeros(releases: dict[int, Release] | None = None) -> pd.DataFrame:
    """Near-zero fares by airline and month, and whether the airline's own part was exactly nothing."""
    releases = releases or on_record()
    return pd.concat([pd.read_parquet(config.TABLES / "zeros" / paths(r)[0].name) for r in releases.values()], ignore_index=True)


def load_flows(releases: dict[int, Release] | None = None) -> pd.DataFrame:
    """Passengers by airline, starting airport, other airport, window and one-way or round trip, clean version."""
    releases = releases or on_record()
    return pd.concat([pd.read_parquet(config.TABLES / "flows" / paths(r)[0].name) for r in releases.values()], ignore_index=True)


def load_counts(releases: dict[int, Release] | None = None, clean: bool = False) -> pd.DataFrame:
    releases = releases or on_record()
    return pd.concat([pd.read_parquet(paths(r, clean)[1]) for r in releases.values()], ignore_index=True)


def save_cities(con) -> None:
    """The metro area of every airport, by the government's own numbers."""
    files = ",".join(f"'{r.path.as_posix()}'" for r in on_record().values())
    con.execute(f"select trim(Apt_1) as p, mode(CityMktID_1)::int as city from read_parquet([{files}]) group by 1 order by 1").fetchdf().to_parquet(config.TABLES / "cities.parquet", index=False)


def load_cities() -> pd.Series:
    d = pd.read_parquet(config.TABLES / "cities.parquet").set_index("p").city
    for old, new in SAME_AIRPORT.items():
        d[new] = d.get(old, d.get(new))
    return d
