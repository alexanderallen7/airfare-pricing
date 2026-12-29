"""The monthly job, the same on the laptop and on GitHub (docs/plan.md, amendment 29).

    look        is the next month's ticket file out?
    grade       if it is, score the forecast that was waiting for it
    forecast    save the one for the month after, once its flight counts and price indexes are out too, and timestamp it
    rewrite     the README, the details, the results, the site's data and the site

Each step is skipped if it's done, so running this twice changes nothing and a run that stopped halfway picks up
where it left off. It commits as it goes, because a forecast's record names the commit it was made from.
"""
from __future__ import annotations

import datetime as dt
import subprocess
import sys

import pandas as pd

from . import ahead as A
from . import bts, cli, config, grade, grading, models, outside, report, saved, sitedata, tables
from .results import Results

METHOD_YEARS = 3                                    # years of the price indexes to read again
LATE = 12                                           # days after a file or an input was due before this says something is wrong
KEPT = ("releases", "inputs", "forecasts", "grades", "results", "RESULTS.md", "README.md", "docs/details.md", "docs/fares-light.svg", "docs/fares-dark.svg")


def git(*args: str) -> str:
    return subprocess.run(["git", *args], cwd=config.ROOT, capture_output=True, text=True, check=True).stdout.strip()


def commit(message: str) -> bool:
    """Commit what the job is allowed to change, if any of it changed."""
    git("add", "--", *(p for p in KEPT if (config.ROOT / p).exists()))
    if not git("diff", "--cached", "--name-only"):
        return False
    git("commit", "-m", message)
    print("committed:", message)
    return True


def due(month: int) -> dt.date:
    return dt.date.fromisoformat(sitedata.due(month))


def find(month: int, today: dt.date) -> list[bts.Release]:
    """The releases of a month that are out. Once a file is overdue the search reaches back to before it was due."""
    if today < dt.date.fromisoformat(f"{A.shift(month, 2) // 100}-{A.shift(month, 2) % 100:02d}-01"):
        return []
    return bts.look(month, today, max(LATE, (today - due(month)).days + LATE))


def tables_for(releases, clean: bool, tidy: bool) -> None:
    """Build the tables that are missing, fetching the ticket file for each if it isn't here."""
    con = None
    for r in releases:
        if all(p.exists() for p in tables.paths(r, clean)):
            continue
        bts.fetch(r)
        con = con or config.connect()
        tables.ensure(r, con, clean=clean)
        print("built", r.month, "clean" if clean else "first")
        if tidy:
            r.path.unlink()


def inputs_ready(month: int, today: dt.date) -> str:
    """Get what month's forecast needs besides tickets. Returns what is still missing, or nothing."""
    last = A.shift(month, -1)
    if outside.refresh_series(month // 100 - METHOD_YEARS + 1, month // 100, today):
        print("the price indexes changed")
    index = outside.wide()
    missing = [n for n in outside.INDEXES if month not in index.index or pd.isna(index[n][month])]
    if missing:
        return f"the {' and '.join(missing)} for {sitedata.month_name(month)}"
    for year in sorted({last // 100, A.shift(last, -3) // 100}):
        outside.t100(year, year, again=True)
    seats = outside.t100(A.shift(last, -12) // 100, last // 100).groupby("month").seats.sum()
    if last not in seats or seats[last] < 0.8 * seats[A.shift(last, -12)]:
        return f"the flight counts for {sitedata.month_name(last)}"
    return ""


def forecast(month: int, tidy: bool) -> None:
    """Save and timestamp month's forecast, by the method the plan fixed."""
    tables_for(tables.on_record().values(), True, tidy)
    if cli.uncommitted():
        raise RuntimeError(f"commit these first:\n{cli.uncommitted()}")
    k = cli.known("clean")
    months, t = report.BUILDING + report.TEST, A.shift(report.TEST[-1], 1)
    while t < month:
        months, t = [*months, t], A.shift(t, 1)
    past = models.walk(k, months)
    d = saved.write(k, month, past, grade.THE_MODEL, report.register_test(Results(), past, k, "clean"), due(month).isoformat(), table="clean")
    saved.enter(saved.named(month), month, "clean", "The month's forecast.")
    print(d["groups"], "forecasts for", sitedata.month_name(month), "saved", d["saved_at"], d["sha256"])


def rewrite(new_numbers: bool) -> None:
    """Every page, from the registry. Fares by month and route only change with new tickets or a new forecast."""
    if new_numbers:
        cli.by_route(None)
    cli.grades(None)
    cli.results(None)
    cli.site(None)


def tickets(month: int, today: dt.date, file: str | None, tidy: bool) -> bool:
    """Fetch month's file if it's out, and grade the forecasts that were waiting for it."""
    found = [bts.parse_name(file)] if file else find(month, today)
    if any(r.month != month for r in found):
        sys.exit(f"the next month is {month}, and that file is for {found[0].month}")
    if not found:
        return False
    for r in found:
        bts.fetch(r)
        print("fetched", r.file)
    for table in {e["table"] for e in saved.index() if e["month"] == month} | {"clean"}:       # an old forecast can be on the first table
        tables_for(found, table == "clean", False)
    for g in grading.grade_all():
        print("graded", g["name"], {k: round(100 * v, 2) for k, v in g["first_release"]["miss"].items()})
    if tidy:
        for r in found:
            r.path.unlink(missing_ok=True)
    commit(f"Add the {sitedata.month_name(month)} tickets and grade the forecast")
    return True


def next_forecast(month: int, today: dt.date, tidy: bool) -> tuple[bool, str]:
    """Save month's forecast if everything it needs is out. Returns whether it did, and what is wrong if something is."""
    name = sitedata.month_name(month)
    wait = inputs_ready(month, today)
    commit(f"Update the price indexes for the {name} forecast")
    if wait:
        print(f"the {name} forecast is waiting for {wait}")
        late = (today - due(A.shift(month, -1))).days > LATE + 5
        return False, f"the {name} forecast is still waiting for {wait}" if late else ""
    if find(month, today):
        return False, f"the {name} tickets are already out, so no forecast was saved for that month"
    forecast(month, tidy)
    commit(f"Save the {name} forecast")
    return True, ""


def tryout(tidy: bool) -> None:
    """Everything the job needs, tried on the newest month without saving anything: each source is read again, the tables are
    built, and the month's forecast is made from what came before it and has to get the score on record."""
    last = max(tables.on_record())
    for r in list(tables.on_record().values())[-1:]:
        print(r.file, "found" if r in bts.look(last, dt.date.fromisoformat(r.date)) else "NOT FOUND")
    for n in outside.INDEXES:
        print(n, "through", outside.fetch_index(n, last // 100 - 1, last // 100).month.max())
    tables_for(tables.on_record().values(), True, tidy)
    k = cli.known("clean")
    print("flight counts through", k.t100.month.max())
    past = models.walk(k.before(last), [m for m in report.BUILDING + report.TEST if m < last])
    f = saved.make(k.before(last), last, past, grade.THE_MODEL)
    got, was = grading.score(f, k.fares[k.fares.month == last])["miss"]["forecast"], Results.load().entries[f"clean.test.{last}.{grade.THE_MODEL}"]["value"]
    print(f"{sitedata.month_name(last)}: {100 * got:.3f}% here and {100 * was:.3f}% on record")
    if abs(got - was) > 0.0005:
        sys.exit("the score is not the one on record")


def run(push: bool = False, tidy: bool = False, file: str | None = None, today: dt.date | None = None) -> None:
    today = today or dt.date.today()
    if git("status", "--porcelain", "src", "docs", "site", *KEPT):
        sys.exit("there are changes that aren't committed. Commit them first, so the job's own commits hold only its own work")
    if push:
        git("pull", "--ff-only")
    problems = []
    try:
        month = A.shift(max(tables.on_record()), 1)
        new = tickets(month, today, file, tidy)
        if not new:
            print(f"no file for {sitedata.month_name(month)} yet. It is expected around {sitedata.day(sitedata.due(month))}")
            late = (today - due(month)).days
            if late > LATE:
                problems.append(f"the {sitedata.month_name(month)} tickets are {late} days late. Look at {bts.PAGE}, and if the file is there run this again with --file and its name")
        month = A.shift(max(tables.on_record()), 1)                   # the first month with no tickets, which should have a forecast waiting
        made = False
        if not any(e["month"] == month for e in saved.index()):
            made, problem = next_forecast(month, today, tidy)
            problems += [problem] if problem else []
        try:
            cli.stamps(None)
        except Exception as e:                                        # noqa: BLE001  the forecast is committed already, and tomorrow's run tries again
            problems.append(f"the timestamps didn't work: {e}")
        if new or made:
            tables_for(tables.on_record().values(), True, tidy)
        rewrite(new or made)
        commit("Rebuild the pages" if new or made else "Finish the timestamps")
        cli.check(None)
    finally:
        if push:                                                      # whatever was committed is kept, even if a later step failed
            git("push")
    if problems:
        sys.exit("\n".join(problems))
