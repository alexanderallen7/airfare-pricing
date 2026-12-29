"""Everything that isn't a ticket: seats and flights (T-100), jet fuel and two airfare price indexes (docs/plan.md, section 3).

T-100 comes from the download form on TranStats, one year at a time. The price indexes come from the Bureau of
Labor Statistics API. EIA turns scripts away, so its monthly fuel prices are kept in a small file that is
read off its page by hand and says when.
"""
from __future__ import annotations

import datetime as dt
import io
import re
import zipfile
from html import unescape

import pandas as pd
import requests

from . import config
from .bts import AGENT

T100_PAGE = "https://www.transtats.bts.gov/DL_SelectFields.aspx?gnoyr_VQ=GDM&QO_fu146_anzr=Nv4%20Pn44vr45"
T100_FIELDS = ("DEPARTURES_PERFORMED", "SEATS", "PASSENGERS", "DISTANCE", "UNIQUE_CARRIER", "ORIGIN", "ORIGIN_COUNTRY", "DEST", "DEST_COUNTRY",
               "YEAR", "MONTH", "CLASS")
BLS = "https://api.bls.gov/publicAPI/v1/timeseries/data/"
INDEXES = {"cpi": "CUUR0000SETG01", "ppi": "PCU4811114811111"}
SERIES = config.ROOT / "inputs" / "monthly_series.csv"          # committed, so a saved forecast can be traced to its inputs


def hidden(page: str) -> dict[str, str]:
    """The form's own hidden fields, which the server wants back."""
    out = {}
    for tag in re.findall(r"<input[^>]+type=[\"']hidden[\"'][^>]*>", page, re.I):
        name, value = re.search(r"name=[\"']([^\"']*)", tag), re.search(r"value=[\"']([^\"']*)", tag)
        if name:
            out[name[1]] = unescape(value[1]) if value else ""
    return out


def fetch_t100(year: int, session=None) -> pd.DataFrame:
    """One year of every U.S. airline's flights, added up by route and month."""
    s = session or requests.Session()
    s.headers.update(AGENT)
    page = s.get(T100_PAGE, timeout=120)
    page.raise_for_status()
    form = hidden(page.text) | {"cboGeography": "All", "cboYear": str(year), "cboPeriod": "All", "btnDownload": "Download"}
    form |= {name: "on" for name in re.findall(r"<input[^>]+type=[\"']checkbox[\"'][^>]*name=[\"']([^\"']+)", page.text, re.I) if name in T100_FIELDS}
    missing = set(T100_FIELDS) - set(form)
    if missing:
        raise RuntimeError(f"the T-100 form no longer has {sorted(missing)}")
    r = s.post(T100_PAGE, data=form, timeout=600)
    r.raise_for_status()
    if r.content[:2] != b"PK":
        raise RuntimeError(f"the T-100 form sent back {r.headers.get('Content-Type')} and not a zip")
    with zipfile.ZipFile(io.BytesIO(r.content)) as z:
        name = next(n for n in z.namelist() if n.lower().endswith(".csv") and "read" not in n.lower())
        raw = pd.read_csv(z.open(name))
    raw.columns = [c.strip().lower() for c in raw.columns]
    return raw


def routes(raw: pd.DataFrame) -> pd.DataFrame:
    """Scheduled passenger flights inside the United States, by route (either direction) and month."""
    d = raw[(raw.origin_country == "US") & (raw.dest_country == "US") & (raw["class"] == "F") & (raw.seats > 0) & (raw.origin != raw.dest)]
    d = d.assign(a=d[["origin", "dest"]].min(axis=1), b=d[["origin", "dest"]].max(axis=1), t=d.year * 100 + d.month)
    out = d.groupby(["t", "a", "b"], as_index=False).agg(flights=("departures_performed", "sum"), seats=("seats", "sum"), flown=("passengers", "sum"), miles=("distance", "max"))
    return out.rename(columns={"t": "month"})


def t100(first: int = 2023, last: int | None = None, again: bool = False) -> pd.DataFrame:
    last = last or dt.date.today().year
    parts = []
    for year in range(first, last + 1):
        path = config.TABLES / "t100" / f"{year}.parquet"
        if again or not path.exists():
            path.parent.mkdir(parents=True, exist_ok=True)
            routes(fetch_t100(year)).to_parquet(path, index=False)
        parts.append(pd.read_parquet(path))
    return pd.concat(parts, ignore_index=True)


def by_operator(raw: pd.DataFrame) -> pd.DataFrame:
    """The same flights by the airline that flew them, which for a small jet is often not the airline that sold them."""
    d = raw[(raw.origin_country == "US") & (raw.dest_country == "US") & (raw["class"] == "F") & (raw.seats > 0) & (raw.origin != raw.dest)]
    d = d.assign(a=d[["origin", "dest"]].min(axis=1), b=d[["origin", "dest"]].max(axis=1), month=d.year * 100 + d.month, operator=d.unique_carrier.str.strip())
    return d.groupby(["month", "a", "b", "operator"], as_index=False).agg(flights=("departures_performed", "sum"), seats=("seats", "sum"), flown=("passengers", "sum"))


def t100_by_operator(first: int = 2025, last: int = 2026, again: bool = False) -> pd.DataFrame:
    parts = []
    for year in range(first, last + 1):
        path = config.TABLES / "t100_operators" / f"{year}.parquet"
        if again or not path.exists():
            path.parent.mkdir(parents=True, exist_ok=True)
            by_operator(fetch_t100(year)).to_parquet(path, index=False)
        parts.append(pd.read_parquet(path))
    return pd.concat(parts, ignore_index=True)


def fetch_index(name: str, first: int, last: int) -> pd.DataFrame:
    """One BLS index by month, for at most ten years. A month BLS has no value for is left out."""
    r = requests.post(BLS, json={"seriesid": [INDEXES[name]], "startyear": str(first), "endyear": str(last)}, headers=AGENT, timeout=60)
    r.raise_for_status()
    d = r.json()
    if d["status"] != "REQUEST_SUCCEEDED":
        raise RuntimeError(f"BLS answered {d['status']} for {name}: {d.get('message')}")
    rows = [(name, int(x["year"]) * 100 + int(x["period"][1:]), float(x["value"]), any(f.get("code") == "P" for f in x["footnotes"]))
            for x in d["Results"]["series"][0]["data"] if re.fullmatch(r"M(0[1-9]|1[0-2])", x["period"]) and re.fullmatch(r"[\d.]+", x["value"])]
    return pd.DataFrame(rows, columns=["series", "month", "value", "preliminary"]).sort_values("month", ignore_index=True)


def refresh_series(first: int, last: int, today: dt.date | None = None) -> bool:
    """Bring both price indexes up to date in the committed file. BLS revises the producer index for four months, so
    a changed value replaces the old one. Fuel stays as it is, because no forecast uses it. True if anything changed."""
    old = series().set_index(["series", "month"])
    new = pd.concat([fetch_index(n, first, last) for n in INDEXES]).set_index(["series", "month"])
    was = old.reindex(new.index)
    moved = new[(was.value != new.value) | (was.preliminary.astype("boolean").fillna(True) != new.preliminary)]
    if not len(moved):
        return False
    d = pd.concat([old.drop(moved.index, errors="ignore"), moved.assign(read=(today or dt.date.today()).isoformat())]).reset_index()
    order = list(dict.fromkeys(old.reset_index().series))
    d = d.assign(o=d.series.map(order.index)).sort_values(["o", "month"]).drop(columns="o")
    config.save_text(SERIES, d[["series", "month", "value", "preliminary", "read"]].to_csv(index=False, lineterminator="\n"))
    return True


def series() -> pd.DataFrame:
    """Fuel and both indexes by month: series, month, value, preliminary, read."""
    return pd.read_csv(SERIES)


def wide() -> pd.DataFrame:
    return series().pivot(index="month", columns="series", values="value")
