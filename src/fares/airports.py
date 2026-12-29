"""City names for airport codes, from the Bureau of Transportation Statistics' own list, kept for the airports in the fares."""
from __future__ import annotations

import io

import pandas as pd
import requests

from . import config
from .bts import AGENT

LIST = "https://www.transtats.bts.gov/Download_Lookup.asp?Y11x72=Y_NVecbeg"
FILE = config.ROOT / "inputs" / "airports.csv"
# The list files these under "TT", an old code for the Pacific islands.
ISLANDS = {"GUM": "Guam", "PPG": "Pago Pago, American Samoa", "ROP": "Rota, Northern Mariana Islands", "SPN": "Saipan, Northern Mariana Islands", "TIQ": "Tinian, Northern Mariana Islands"}


def fetch(codes: set[str]) -> pd.DataFrame:
    r = requests.get(LIST, headers=AGENT, timeout=120)
    r.raise_for_status()
    d = pd.read_csv(io.BytesIO(r.content), encoding="latin-1", dtype=str, keep_default_na=False)
    d = d[d.Code.isin(codes)].assign(city=lambda x: x.Description.str.split(":").str[0].str.strip(), airport=lambda x: x.Description.str.split(":").str[1:].str.join(":").str.strip())
    d = d.rename(columns={"Code": "code"})[["code", "city", "airport"]].sort_values("code")
    d["city"] = d.code.map(ISLANDS).fillna(d.city)
    missing = sorted(codes - set(d.code))                                     # a code the list doesn't have is shown as it is
    d = pd.concat([d, pd.DataFrame({"code": missing, "city": missing, "airport": ""})]).sort_values("code")
    config.save_text(FILE, d.to_csv(index=False, lineterminator="\n"))
    return d


def cities() -> dict[str, str]:
    return dict(pd.read_csv(FILE, dtype=str, keep_default_na=False)[["code", "city"]].to_numpy())
