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

COLUMNS = ("RpYear", "RpMonth", "CouponSeg", "TotalAmt", "TaxAmt", "DollarCred", "NumPax", "PurWinGrp", "Apt_1", "Apt_2", "Apt_3",
           "MktCarrier_1", "MktCarrier_2", "ViaApt_1", "ViaApt_2", "Coupon_SegDist_1")


def _airline(column: str) -> str:
    whens = " ".join(f"when '{a}' then '{b}'" for a, b in SAME_AIRLINE.items())
    return f"case trim({column}) {whens} else trim({column}) end"


def legs_sql(source: str) -> str:
    """Every ticket with what the plan needs to keep it or leave it out. `why` is null for the ones that stay."""
    blank = "coalesce(trim({0}), '') = ''"
    one = "CouponSeg = 1"
    trip = f"CouponSeg = 2 and Apt_1 = Apt_3 and {_airline('MktCarrier_1')} = {_airline('MktCarrier_2')}"
    return f"""
    select RpYear::int * 100 + RpMonth::int as month, {_airline('MktCarrier_1')} as airline,
           least(trim(Apt_1), trim(Apt_2)) as a, greatest(trim(Apt_1), trim(Apt_2)) as b, trim(PurWinGrp) as win, NumPax as pax,
           case when {one} then TotalAmt else TotalAmt / 2 end as fare, {one} as one_way, Coupon_SegDist_1 as miles,
           case when not ({one} or ({trip})) then 'more than a one-way or a round trip on one airline'
                when not ({blank.format('ViaApt_1')} and ({one} or {blank.format('ViaApt_2')})) then 'a stop on the way'
                when TotalAmt is null then 'no amount'
                when TotalAmt / CouponSeg < {MIN_FARE} then 'under $15 each way'
                when TotalAmt <= TaxAmt then 'tax is the whole price'
                when DollarCred = 0 then 'marked in DollarCred'
                when trim(PurWinGrp) not in {WINDOWS} or PurWinGrp is null then 'an unknown booking window'
           end as why
    from {source}"""


GROUPS = """
    select month, airline, a, b, win, sum(pax)::int as pax, sum(fare * pax) / sum(pax) as fare, coalesce(stddev_samp(fare), 0) as sd,
           quantile_cont(fare, 0.10) as p10, quantile_cont(fare, 0.25) as p25, median(fare) as p50, quantile_cont(fare, 0.75) as p75,
           quantile_cont(fare, 0.90) as p90, avg(one_way::int) as one_way, max(miles) as miles
    from legs where why is null group by all"""


def build(source: Path, con=None) -> tuple[pd.DataFrame, pd.DataFrame]:
    """The fares table for one file of tickets, and the count of tickets kept and left out by reason."""
    con = con or config.connect()
    tickets = f"read_parquet('{Path(source).as_posix()}')"
    con.execute("create or replace temp view legs as " + legs_sql(tickets))
    table = con.execute(GROUPS).fetchdf().sort_values(["month", "airline", "a", "b", "win"], ignore_index=True)
    counts = con.execute("select month, coalesce(why, 'kept') as why, sum(pax)::bigint as tickets, sum(fare * pax) as dollars from legs group by all").fetchdf()
    return table, counts.sort_values(["month", "tickets"], ascending=[True, False], ignore_index=True)


def paths(release: Release) -> tuple[Path, Path]:
    stem = release.file.replace(".zip", "").replace("DB1C.PUBLIC.", "")
    return config.TABLES / "fares" / f"{stem}.parquet", config.TABLES / "counts" / f"{stem}.parquet"


def ensure(release: Release, con=None, again: bool = False) -> None:
    """Build one release's table unless it is there. A reissued month gets a new file and the old one stays."""
    fares, counts = paths(release)
    if again or not (fares.exists() and counts.exists()):
        table, left = build(release.path, con)
        if set(table.month) - {release.month}:
            raise ValueError(f"{release.file} holds other months: {sorted(set(table.month))}")
        for df, path in ((table, fares), (left, counts)):
            path.parent.mkdir(parents=True, exist_ok=True)
            df.to_parquet(path, index=False)


def on_record() -> dict[int, Release]:
    """The newest downloaded release of each month."""
    return newest(json.loads(p.read_text(encoding="utf-8"))["file"] for p in config.RELEASES.glob("DB1C*.json"))


def load(releases: dict[int, Release] | None = None) -> pd.DataFrame:
    """The fares table over every month, one release each."""
    releases = releases or on_record()
    df = pd.concat([pd.read_parquet(paths(r)[0]) for r in releases.values()], ignore_index=True)
    return df


def load_counts(releases: dict[int, Release] | None = None) -> pd.DataFrame:
    releases = releases or on_record()
    return pd.concat([pd.read_parquet(paths(r)[1]) for r in releases.values()], ignore_index=True)
