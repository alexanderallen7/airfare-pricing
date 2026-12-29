"""python -m fares <command>

  fetch FILE...            download the ticket files with these names and record each release
  tables                   build the fares table for every release on record
  test                     run the month-by-month test and register its numbers
  forecast MONTH RELEASE   save the forecast for MONTH (yyyymm), expected to be published on RELEASE (yyyy-mm-dd)
  normal                   predict every fare from similar routes, write the review list and register its numbers
  results                  write RESULTS.md and README.md from the registry
  check                    check saved forecasts against their records, and the pages against the registry
"""
from __future__ import annotations

import argparse
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

import pandas as pd

from . import ahead, bts, config, grade, models, normal, outside, report, saved, tables
from .results import Results, fill

TEMPLATE = config.ROOT / "docs" / "README.template.md"
README = config.ROOT / "README.md"


def known() -> ahead.Known:
    return ahead.Known(tables.load(), outside.t100(2022), outside.wide())


def pages(r: Results) -> dict:
    return {config.RESULTS_MD: r.markdown(), README: fill(TEMPLATE.read_text(encoding="utf-8"), r)}


def fetch(a) -> None:
    with ThreadPoolExecutor(2) as pool:
        for d in pool.map(bts.fetch, [bts.parse_name(n) for n in a.files]):
            print(d["file"], d["parquet_sha256"])


def build(a) -> None:
    con = config.connect()
    for p in sorted(config.RELEASES.glob("DB1C*.json")):
        tables.ensure(bts.parse_name(p.stem + ".zip"), con)
    for r in tables.on_record().values():
        tables.ensure(r, con, clean=True)
    tables.save_cities(con)
    print(len(tables.load()), "groups by month")


def test(a) -> None:
    k = known()
    d = models.walk(k, report.BUILDING + report.TEST)
    d.to_parquet(report.WALK, index=False)
    r = Results.load()
    r.drop("data.", "test.", "decision.", "scores.", "ranges.", "airline.", "reissues.")
    report.register_data(r, tables.load_counts())
    report.register_test(r, d, k)
    report.register_reissues(r)
    r.save()
    print((models.table(d) * 100).round(2).to_string())


def forecast(a) -> None:
    dirty = subprocess.run(["git", "status", "--porcelain", "src", "inputs", "releases", "docs/plan.md"], cwd=config.ROOT, capture_output=True, text=True, check=True).stdout
    if dirty:
        sys.exit(f"commit these first, so the record points at the code that made the forecast:\n{dirty}")
    k = known()
    past = pd.read_parquet(report.WALK)
    choice = grade.decide(past[past.month.isin(report.TEST)])["publish"]
    r = Results.load()
    d = saved.write(k, a.month, past, choice, report.register_test(Results(), past, k), a.release)
    r.drop(f"forecast.{a.month}.")
    report.register_forecast(r, a.month)
    r.save()
    print(d["groups"], "forecasts saved", d["saved_at"], d["sha256"])


def similar(a) -> None:
    fares, flows, t100 = tables.load(clean=True), tables.load_flows(), normal.one_code(outside.t100(2025))
    d = normal.predict(normal.frame(fares, normal.traits(fares, flows, t100, tables.load_cities())))
    d.to_parquet(config.TABLES / "normal.parquet", index=False)
    r = Results.load()
    r.drop("passes.", "clean.", "normal.", "review.", "late.", "allegiant.")
    report.register_passes(r, tables.load_counts(clean=True), fares, tables.load())
    report.register_normal(r, d)
    report.register_windows(r, fares, flows, t100, config.connect())
    r.save()


def results(a) -> None:
    for path, text in pages(Results.load()).items():
        config.save_text(path, text)
        print("wrote", path.name)


def check(a) -> None:
    bad = [p.name for p in sorted(config.FORECASTS.glob("*")) if p.is_dir() and not saved.check(int(p.name.replace("-", "")))]
    bad += [p.name for p, text in pages(Results.load()).items() if not p.exists() or p.read_text(encoding="utf-8") != text]
    if bad:
        sys.exit(f"does not match: {', '.join(bad)}")
    print("saved forecasts match their records, and the pages match the registry")


def main() -> None:
    p = argparse.ArgumentParser(prog="python -m fares", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(required=True)
    for name, f in (("fetch", fetch), ("tables", build), ("test", test), ("forecast", forecast), ("normal", similar), ("results", results), ("check", check)):
        s = sub.add_parser(name)
        s.set_defaults(run=f)
        if name == "fetch":
            s.add_argument("files", nargs="+")
        if name == "forecast":
            s.add_argument("month", type=int)
            s.add_argument("release")
    a = p.parse_args()
    a.run(a)
