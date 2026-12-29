"""Paths, limits and the thresholds fixed in docs/plan.md."""
from __future__ import annotations

import os
import time
from pathlib import Path

ROOT = Path(os.environ.get("FARES_ROOT", Path(__file__).resolve().parents[2]))
DATA = Path(os.environ.get("FARES_DATA", ROOT / "data"))
RAW = DATA / "parquet"                      # the government's own Parquet files, one per release
TABLES = DATA / "tables"                    # what this project builds from them
TMP = DATA / "tmp"                          # DuckDB spills here
RELEASES = ROOT / "releases"                # which release each month came from, committed
FORECASTS = ROOT / "forecasts"              # saved forecasts, committed and never edited
RESULTS_JSON = ROOT / "results" / "results.json"
RESULTS_MD = ROOT / "RESULTS.md"

MIN_FREE_GB = float(os.environ.get("FARES_MIN_FREE_GB", 20))      # stop rather than fill the laptop's drive. A rented runner is smaller


def save_text(path: Path, text: str, tries: int = 6, wait: float = 0.1) -> None:
    """Write a text file with plain line ends. Windows can hold a file for a moment, so a refusal is tried again."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    for i in range(tries):
        try:
            path.write_text(text, encoding="utf-8", newline="\n")
            return
        except OSError:
            if i == tries - 1:
                raise
            time.sleep(wait * 2 ** i)


def connect(memory: str = "5GB", threads: int = 8):
    """A DuckDB connection that stays inside the laptop's limits and spills inside the project."""
    import duckdb
    TMP.mkdir(parents=True, exist_ok=True)
    con = duckdb.connect()
    con.execute(f"SET memory_limit='{os.environ.get('FARES_MEMORY', memory)}'")
    con.execute(f"SET threads={int(os.environ.get('FARES_THREADS', threads))}")
    con.execute(f"SET temp_directory='{TMP.as_posix()}'")
    con.execute("SET preserve_insertion_order=false")
    con.execute("SET enable_progress_bar=false")
    return con
