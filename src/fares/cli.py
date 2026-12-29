"""python -m fares <command>

  fetch FILE...            download the ticket files with these names and record each release
  tables                   build the fares table for every release on record
  test                     run the month-by-month test on both tables of fares and register its numbers
  forecast MONTH RELEASE   save the forecast for MONTH (yyyymm), expected to be published on RELEASE (yyyy-mm-dd)
  grade                    grade every saved forecast whose month is out
  stamp                    timestamp every saved forecast that has no proof, and finish the proofs that are ready
  rehearse MONTH           make MONTH's forecast from what was public before it, and grade it, without saving either
  normal                   predict every fare from similar routes, write the review list and register its numbers
  demand                   estimate how passengers respond to price, and say whether the answer can be used
  simulate                 sell one made-up flight three ways
  rivals                   compare fares where an airline came or left, and where Spirit stopped flying
  planner                  work out how many routes and weeks a price test needs
  cases                    work out the facts for the three routes the site works through
  workbook                 write the Excel workbook, and compare its formulas with Python (needs desktop Excel)
  routes                   write every route's fares by month for the site, and compare booking windows on the same route
  sql                      run the queries in sql/ and compare them with the registry
  results                  write RESULTS.md, README.md and docs/details.md from the registry
  site                     build the website into _site
  update                   the monthly job: look for the next ticket file, grade, forecast the month after, rebuild the pages and site
  check                    check saved forecasts against their records, and the pages against the registry
"""
from __future__ import annotations

import argparse
import datetime as dt
import io
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import pandas as pd

from . import ahead, bts, cases, config, demand, grade, grading, models, normal, outside, picture, report, saved, sitedata, tables
from .results import Results, fill

README, DETAILS = config.ROOT / "README.md", config.ROOT / "docs" / "details.md"
TEMPLATES = {README: config.ROOT / "docs" / "README.template.md", DETAILS: config.ROOT / "docs" / "details.template.md"}


def known(table: str = "first") -> ahead.Known:
    """Everything the forecasts use, on the first table of fares or the clean one."""
    clean, t100 = table == "clean", outside.t100(2022, max(tables.on_record()) // 100)
    return ahead.Known(tables.load(clean=clean), normal.one_code(t100) if clean else t100, outside.wide())


def pages(r: Results) -> dict:
    """Every page the code writes outside the site, and what it should say now."""
    text = {path: fill(source.read_text(encoding="utf-8").replace("[[ scores ]]", sitedata.scores_markdown()), r) for path, source in TEMPLATES.items()}
    return {config.RESULTS_MD: r.markdown(), **text, **picture.both(r)}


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


def _walk(table: str) -> pd.DataFrame:
    return models.walk(known(table), report.BUILDING + report.TEST)


def _other_weights(pair: tuple[float, float]) -> pd.DataFrame:
    return models.with_weights(known("clean"), [202608, 202609], *pair)


def _without_indexes(_) -> pd.DataFrame:
    k = known("clean")
    k.index = k.index * 0 + 1.0                                                                    # indexes that never move say nothing
    return models.walk(k, report.BUILDING + report.TEST)


def test(a) -> None:
    with ProcessPoolExecutor(2) as pool:
        walks = dict(zip(report.WALKS, pool.map(_walk, report.WALKS)))
    r = Results.load()
    r.drop("data.", "first.", "clean.test", "clean.decision", "clean.months", "clean.weights", "clean.no_index", "clean.scores", "clean.ranges", "clean.airline", "reissues.")
    report.register_data(r, tables.load_counts())
    for table, d in walks.items():
        d.to_parquet(report.WALKS[table], index=False)
        report.register_test(r, d, known(table), table)
        print(table, (models.table(d) * 100).round(2).to_string(), sep="\n")
    with ProcessPoolExecutor(2) as pool:
        without = pool.submit(_without_indexes, None)
        report.register_weights(r, dict(zip(report.OTHER_WEIGHTS, pool.map(_other_weights, report.OTHER_WEIGHTS.values()))))
        report.register_no_index(r, without.result())
    report.register_reissues(r)
    r.save()


def uncommitted() -> str:
    """Changes to anything a forecast is made from. Its record names a commit, so these have to be in one first."""
    return subprocess.run(["git", "status", "--porcelain", "src", "inputs", "releases", "docs/plan.md"], cwd=config.ROOT, capture_output=True, text=True, check=True).stdout


def forecast(a) -> None:
    if uncommitted():
        sys.exit(f"commit these first, so the record points at the code that made the forecast:\n{uncommitted()}")
    k, name = known(a.table), a.name or saved.named(a.month)
    past = pd.read_parquet(report.WALKS[a.table])
    choice = grade.decide(past[past.month.isin(report.TEST)])["publish"]
    r = Results.load()
    d = saved.write(k, a.month, past, choice, report.register_test(Results(), past, k, a.table), a.release, name, a.table)
    saved.enter(name, a.month, a.table, a.why)
    r.drop(f"forecast.{name}.")
    report.register_forecast(r, name)
    r.save()
    print(d["groups"], "forecasts saved", d["saved_at"], d["sha256"])


def rehearse(a) -> None:
    r = Results.load()
    for table in report.WALKS:
        k, past = known(table), pd.read_parquet(report.WALKS[table])
        f = saved.make(k.before(a.month), a.month, past[past.month < a.month], grade.THE_MODEL)
        f = pd.read_csv(io.StringIO(f.to_csv(index=False, float_format="%.2f")))                   # graded on the cents a file would hold
        g = grading.score(f, k.fares[k.fares.month == a.month])
        report.register_rehearsal(r, a.month, table, g)
        print(table, g["graded"], "graded of", g["forecasts"], {m: round(100 * v, 2) for m, v in g["miss"].items()}, "ranges held", round(g["ranges_held"], 3))
    r.save()


def stamps(a) -> None:
    from . import stamp
    for e in saved.index():
        for name in ("forecast.csv", "record.json"):
            path = saved.folder(e["name"]) / name
            if not stamp.proof(path).exists():
                print(e["name"], name, "sent to", len(stamp.stamp(path)), "servers")
            done = bool(stamp.blocks(path)) or stamp.upgrade(path)
            print(e["name"], name, "in the blockchain" if done else "waiting for a block")


def grades(a) -> None:
    done = grading.grade_all()
    r = Results.load()
    r.drop("grade.")
    report.register_grades(r, done)
    r.save()
    print("\n".join(f"{g['name']}: {100 * g['first_release']['miss']['forecast']:.2f}%, last month's fare {100 * g['first_release']['miss']['fare_last_month']:.2f}%" for g in done) or "no saved forecast has its month out yet")


def similar(a) -> None:
    fares, flows, t100 = tables.load(clean=True), tables.load_flows(), normal.one_code(outside.t100(2025))
    d = normal.predict(normal.frame(fares, normal.traits(fares, flows, t100, tables.load_cities())))
    d.to_parquet(config.TABLES / "normal.parquet", index=False)
    r = Results.load()
    r.drop("near_zero.", "clean.kept", "normal.", "review.", "late.", "allegiant.")
    report.register_near_zero(r, tables.load_counts(clean=True), tables.load_zeros(), fares, tables.load())
    report.register_normal(r, d)
    report.register_windows(r, fares, flows, t100, config.connect())
    r.save()


def response(a) -> None:
    fares, flown = tables.load(clean=True), normal.one_code(outside.t100(2022))
    seats, fuel = demand.seats_by_airline(outside.t100_by_operator(), demand.sold_by()), outside.wide().fuel
    early = fares[fares.month <= 202512].assign(x=lambda d: d.fare * d.pax).groupby(["a", "b"])[["x", "pax"]].sum()
    r = Results.load()
    r.drop("demand.")
    report.register_demand(r, demand.changes(fares, seats, fuel), demand.changes(fares, seats, fuel, 12), early.x / early.pax, flown)
    r.save()


def comings(a) -> None:
    r = Results.load()
    r.drop("rivals.")
    with ProcessPoolExecutor(5) as pool:
        report.register_rivals(r, tables.load(clean=True), tables.load_flows(), normal.one_code(outside.t100(2025)), tables.load_cities(), outside.t100_by_operator(2024), demand.sold_by(), pool)
    r.save()


def plan(a) -> None:
    r = Results.load()
    r.drop("planner.")
    report.register_planner(r, tables.load(clean=True))
    r.save()


def three(a) -> None:
    r = Results.load()
    r.drop("three.")
    cases.register(r, cases.everything())
    r.save()


def sql(a) -> None:
    from . import queries
    con, r, bad, n = queries.ready(queries.files()), Results.load(), [], 0
    for name in queries.NAMES:
        d = queries.run(con, name)
        checked = queries.pairs(name, d, r)
        bad, n = bad + queries.wrong(checked), n + len(checked)
        print(f"\n{name}: {len(d):,} rows, {len(checked)} numbers compared with the registry\n{d.head(8).to_string(index=False)}")
    if bad:
        sys.exit("\n".join(["", "does not match:", *bad]))
    r.drop("sql.")
    r.add("sql.compared", n, f"{n:,}", "cli.sql", "numbers from the queries in sql/ compared with this registry, all the same")
    r.save()
    print(f"\nall {n} numbers match")


def book(a) -> None:
    from . import exceltools, workbook
    d = pd.read_parquet(config.TABLES / "normal.parquet")
    r = Results.load()
    r.drop("workbook.")
    fares, routes = workbook.rows(d, report.NAMES)
    workbook.register(r, fares, routes)
    new = workbook.PATH.with_name("new.xlsx")                                                     # the published copy stays until the new one passes
    workbook.write(new, fares, routes, r)
    done, proof = exceltools.finish(new), exceltools.prove(new, fares, routes, a.routes)
    if done["problems"] or proof["failed"] or not done["checks"].startswith("Pass"):
        sys.exit("\n".join([done["checks"], *done["problems"][:20], *proof["failed"][:20]]))
    workbook.register_proof(r, done, proof)
    new.replace(workbook.PATH)
    r.save()
    print(done["checks"], f"{proof['numbers']:,} numbers on {proof['routes']} routes match Python, furthest apart {proof['worst']:.1g}")


def flight(a) -> None:
    r = Results.load()
    r.drop("sim.")
    report.register_simulation(r, tables.load(clean=True), outside.t100(2025))
    r.save()


def by_route(a) -> None:
    fares = tables.load(clean=True)
    sitedata.write(fares, report.NAMES, pd.read_csv(report.ROUTES))
    r = Results.load()
    r.drop("windows.")
    sitedata.register_same_route(r, fares)
    counts = tables.load_counts(clean=True)
    kept = int(counts[counts.why == "kept"].tickets.sum())
    r.add("tickets.kept_millions", round(kept / 1e6), f"{kept / 1e6:.0f} million", "cli.by_route", "the same, rounded")
    r.add("tickets.kept", kept, f"{kept:,}", "cli.by_route", "tickets in the clean table, every month so far")
    r.save()


def monthly(a) -> None:
    from . import update
    if a.tryout:
        return update.tryout(a.tidy)
    update.run(push=a.push, tidy=a.tidy, file=a.file, today=a.today)


def site(a) -> None:
    from . import site as s
    print(*(p.name for p in s.build()), "in", s.OUT)


def _proof(name: str) -> str | None:
    """The first Bitcoin block a forecast's proof leads to, once it has one."""
    from . import stamp
    path = saved.folder(name) / "forecast.csv"
    found = stamp.blocks(path) if stamp.proof(path).exists() else []
    return f"in Bitcoin block {min(h for h, _ in found):,}" if found else None


def results(a) -> None:
    r = Results.load()
    r.drop("forecast.", "current.", "monthly.", "scores.")
    for e in saved.index():
        report.register_forecast(r, e["name"])
    sitedata.register(r, _proof(sitedata.current()["name"]))
    r.save()
    for path, text in pages(Results.load()).items():
        config.save_text(path, text)
        print("wrote", path.name)


def check(a) -> None:
    bad = [p.name for p in sorted(config.FORECASTS.glob("*")) if p.is_dir() and not saved.check(p.name)]
    try:
        from . import stamp
        bad += [f"{p.parent.name}/{p.name}" for p in sorted(config.FORECASTS.glob("*/*.ots")) if not stamp.matches(p.with_suffix(""))]
    except ImportError:
        print("opentimestamps is not installed, so the proofs were not read")
    bad += [p.name for p, text in pages(Results.load()).items() if not p.exists() or p.read_text(encoding="utf-8") != text]
    if bad:
        sys.exit(f"does not match: {', '.join(bad)}")
    print("saved forecasts match their records, and the pages match the registry")


def main() -> None:
    p = argparse.ArgumentParser(prog="python -m fares", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(required=True)
    for name, f in (("fetch", fetch), ("tables", build), ("test", test), ("forecast", forecast), ("grade", grades), ("stamp", stamps), ("rehearse", rehearse), ("normal", similar), ("demand", response), ("simulate", flight), ("rivals", comings), ("planner", plan), ("cases", three), ("workbook", book), ("routes", by_route), ("sql", sql), ("results", results), ("site", site), ("update", monthly), ("check", check)):
        s = sub.add_parser(name)
        s.set_defaults(run=f)
        if name == "fetch":
            s.add_argument("files", nargs="+")
        if name == "forecast":
            s.add_argument("month", type=int)
            s.add_argument("release")
            s.add_argument("--name", help="the folder's name, if it is not the month's")
            s.add_argument("--table", choices=("first", "clean"), default="clean")
            s.add_argument("--why", default="The month's forecast.")
        if name == "workbook":
            s.add_argument("--routes", type=int, default=400, help="how many routes to compare with Python")
        if name == "update":
            s.add_argument("--push", action="store_true", help="push the commits it makes")
            s.add_argument("--tidy", action="store_true", help="delete each ticket file once its tables are built, for a machine with little room")
            s.add_argument("--tryout", action="store_true", help="try every source and remake the newest month's forecast, saving nothing")
            s.add_argument("--file", help="the new ticket file's name, if the search can't find it")
            s.add_argument("--today", type=dt.date.fromisoformat, default=dt.date.today(), help=argparse.SUPPRESS)
        if name == "rehearse":
            s.add_argument("month", type=int)
    a = p.parse_args()
    a.run(a)
