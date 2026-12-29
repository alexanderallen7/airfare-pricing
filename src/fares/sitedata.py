"""What the site shows that isn't a registered result yet: fares by month, every route's fares, and whichever forecast is current.

Everything here is an average over at least 50 sampled tickets, written to results/ so the site can be built without the tickets.
"""
from __future__ import annotations

import datetime as dt
import json

import numpy as np
import pandas as pd

from . import ahead as A
from . import airports, config, grading, saved
from .results import Results, fmt_int, fmt_pct, fmt_signed, fmt_usd

ROUTES = config.ROOT / "results" / "routes.json"
BY_MONTH = config.ROOT / "results" / "fares_by_month.json"
WINDOWS = {"21AP": "late", "2290": "middle", "91UP": "early"}
PUBLIC_SINCE = "2026-12-29"                           # the day the repository went public. A forecast saved later is public the day it is pushed
WINDOWS_IN_WORDS = {"late": "0 to 21 days ahead", "middle": "22 to 90 days ahead", "early": "91 days or more"}
LEAST = 50
MONTHS = ("January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December")


def month_name(month: int, year: bool = True) -> str:
    return MONTHS[month % 100 - 1] + (f" {month // 100}" if year else "")


def day(iso: str) -> str:
    d = dt.date.fromisoformat(iso[:10])
    return f"{MONTHS[d.month - 1]} {d.day}, {d.year}"


def due(month: int) -> str:
    """When a month's tickets should be out: about the 15th of the third month after it."""
    m = A.shift(month, 3)
    return f"{m // 100}-{m % 100:02d}-15"


def by_month(fares: pd.DataFrame) -> dict:
    """The average fare in each window, over the groups big enough to be forecast from, so September matches the forecast's own table."""
    f = fares[fares.pax >= A.MIN_LAST]
    out = {}
    for (m, w), g in f.groupby(["month", "win"]):
        out.setdefault(str(m), {})[WINDOWS[w]] = round(float(np.average(g.fare, weights=g.pax)), 2)
    for m, g in f.groupby("month"):
        out[str(m)]["all"] = round(float(np.average(g.fare, weights=g.pax)), 2)
    return out


def routes(fares: pd.DataFrame, names: dict[str, str], forecast: pd.DataFrame | None, month: int | None, review: pd.DataFrame) -> dict:
    """Every airline's fare on every route by month and window, in dollars, with the current forecast and the normal fare."""
    f = fares[(fares.pax >= LEAST) & fares.airline.isin(names) & (fares.a != fares.b)]
    miles = f.groupby(["a", "b"]).miles.max()
    months = sorted(int(m) for m in f.month.unique())
    at, order = {m: i for i, m in enumerate(months)}, list(WINDOWS)
    out: dict = {}
    for r in f.itertuples():
        one = out.setdefault(f"{r.a}-{r.b}", {"m": None if pd.isna(miles[r.a, r.b]) else int(miles[r.a, r.b]), "x": {}})["x"].setdefault(r.airline, {"f": [[None] * len(months) for _ in order], "p": 0})
        one["f"][order.index(r.win)][at[r.month]] = round(r.fare)
        if r.month == months[-1]:
            one["p"] += int(round(r.pax * 2.5))
    if forecast is not None:
        back = {v: order.index(k) for k, v in saved.WINDOW_NAMES.items()}
        for r in forecast.itertuples():
            one = out.get(f"{r.airport_1}-{r.airport_2}", {"x": {}})["x"].get(r.airline)
            if one:
                one.setdefault("c", [None] * 3)[back[r.booking_window]] = [round(r.forecast), round(r.low), round(r.high)]
    for r in review.itertuples():
        one = out.get(f"{r.airport_1}-{r.airport_2}", {"x": {}})["x"].get(r.airline)
        if one:
            one["n"] = [round(r.fare), round(r.normal_fare)]
    city, used = airports.cities(), {x for k in out for x in k.split("-")}
    return {"months": months, "forecast": month, "names": names, "places": {c: city.get(c, c) for c in sorted(used)}, "routes": dict(sorted(out.items()))}


def write(fares: pd.DataFrame, names: dict[str, str], review: pd.DataFrame) -> None:
    config.save_text(BY_MONTH, json.dumps(by_month(fares), indent=1, sort_keys=True) + "\n")
    e = current()
    f = pd.read_csv(saved.folder(e["name"]) / "forecast.csv") if e else None
    config.save_text(ROUTES, json.dumps(routes(fares, names, f, e and e["month"], review), separators=(",", ":")) + "\n")


def current() -> dict | None:
    """The main forecast for the latest month that has one."""
    main = [e for e in saved.index() if e["status"] == "main"]
    return max(main, key=lambda e: e["month"]) if main else None


def grades() -> dict[str, dict]:
    """Every grade on file, by the forecast's name."""
    return {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in sorted(grading.GRADES.glob("*.json"))}


def register(r: Results, proof: str | None) -> None:
    """The current forecast and the fares by month, under names that don't change from one month to the next."""
    src, e = "sitedata.register", current()
    d = json.loads((saved.folder(e["name"]) / "record.json").read_text(encoding="utf-8"))
    month, last = e["month"], A.shift(e["month"], -1)
    for key, text in (("name", e["name"]), ("month_name", month_name(month)), ("month_short", month_name(month, False)), ("last_month_short", month_name(last, False)),
                      ("saved_on", day(d["saved_at"])), ("public_on", day(max(d["saved_at"][:10], PUBLIC_SINCE))), ("due_on", day(d["expected_release"])), ("sha256", d["sha256"]), ("proof", proof or "waiting for a Bitcoin block")):
        r.add(f"current.{key}", text, text, src)
    graded = e["name"] in grades()
    r.add("current.which", graded, f"The latest one was for {month_name(month)}, and it has been graded." if graded else f"The current one is for {month_name(month)}, with the real fares expected around {day(d['expected_release'])}.", src)
    r.add("current.when", graded, "The real fares are out." if graded else f"The real fares should be out around {day(d['expected_release'])}.", src)
    for k, v in list(r.entries.items()):
        if k.startswith(f"forecast.{e['name']}.") and k.split(".")[2] in ("groups", "routes", "airlines", "all", "late", "middle", "early"):
            r.add("current." + k.split(".", 2)[2], v["value"], v["text"], src, v["note"])
    for m, x in json.loads(BY_MONTH.read_text(encoding="utf-8")).items():
        for w, v in x.items():
            r.add(f"monthly.{m}.{w}", v, fmt_usd(v), "sitedata.by_month", "average fare each way, over groups with at least 100 sampled passengers")
    done = {n: g for n, g in grades().items() if any(e["name"] == n and e["status"] == "main" for e in saved.index())}
    r.add("scores.graded", len(done), fmt_int(len(done)), src, "main forecasts graded so far")
    note = f"No saved forecast has been graded yet. The first grade comes when {month_name(min(e['month'] for e in saved.index()))}'s tickets are out."
    if done:
        g = done[max(done)]
        s = g["first_release"]
        note = f"The last one graded was {month_name(g['month'])}. It missed by {fmt_pct(s['miss']['forecast'], 2)} on average, and last month's fare missed by {fmt_pct(s['miss']['fare_last_month'], 2)}."
    r.add("scores.note", note, note, src)


def scores_markdown() -> str:
    """The README's table of saved forecasts, oldest first."""
    rows = ["| Forecast | Saved | Model | Last month's fare | Moved by last year's change | Ranges held |", "|---|---|---|---|---|---|"]
    g = grades()
    for e in sorted(saved.index(), key=lambda e: (e["month"], e["status"] == "main")):
        d = json.loads((saved.folder(e["name"]) / "record.json").read_text(encoding="utf-8"))
        name = f"{month_name(e['month'])}{' (superseded)' if e['status'] != 'main' else ''}"
        if e["name"] in g:
            s = g[e["name"]]["first_release"]
            moved = s["miss"].get("rule_last_month_moved")
            rows.append(f"| {name} | {day(d['saved_at'])} | {fmt_pct(s['miss']['forecast'], 2)} | {fmt_pct(s['miss']['fare_last_month'], 2)} | {'' if moved is None else fmt_pct(moved, 2)} | {fmt_pct(s['ranges_held'], 0)} |")
        else:
            rows.append(f"| {name} | {day(d['saved_at'])} | due {day(d['expected_release'])} | | | |")
    return "\n".join(rows)


def register_same_route(r: Results, fares: pd.DataFrame) -> None:
    """The three windows on the same airline, route and month.

    The answer depends on whose routes count most, so it's worked out four ways: weighted by the passengers in each
    window, and by all of them. The page gives the lowest and the highest.
    """
    src = "sitedata.register_same_route"
    f = fares[(fares.pax >= A.MIN_LAST) & (fares.a != fares.b)]
    p = f.pivot(index=["month", "airline", "a", "b"], columns="win", values=["fare", "pax"]).dropna().astype(float)
    weights = {name: p.pax[w] for w, name in WINDOWS.items()} | {"all": p.pax.sum(axis=1)}
    code = {name: w for w, name in WINDOWS.items()}

    def over(name: str, w: pd.Series, d: pd.DataFrame = p) -> float:
        w = w.loc[d.index]
        return float(np.average(d.fare[code[name]], weights=w) / np.average(d.fare["2290"], weights=w) - 1)

    for name in WINDOWS.values():
        v = float(np.average(p.fare[code[name]], weights=weights["all"]))
        r.add(f"windows.{name}.fare", v, fmt_usd(v), src, f"same airline, route and month in all three windows, {len(p):,} of them, weighted by everyone who flew")
    late, early = ({k: over(n, w) for k, w in weights.items()} for n in ("late", "early"))
    r.add("windows.late_over_middle", late["all"], fmt_pct(late["all"], 0), src, "how much more, bought 0 to 21 days ahead against 22 to 90, weighted by everyone who flew")
    r.add("windows.late_over_middle.least", min(late.values()), fmt_pct(min(late.values()), 0), src, "the lowest of four weightings")
    r.add("windows.late_over_middle.most", max(late.values()), fmt_pct(max(late.values()), 0), src, "the highest of four weightings")
    far = max(early.values(), key=abs)
    r.add("windows.early_over_middle", far, fmt_pct(abs(far)), src, "gap between 91 or more days ahead and 22 to 90, either way. The largest of four weightings")
    g4 = p[p.index.get_level_values("airline") == "G4"]
    v = over("early", weights["all"], g4)
    r.add("windows.G4.early_over_middle", v, fmt_signed(v, 0), src, f"Allegiant, bought 91 or more days ahead against 22 to 90. {len(g4):,} routes and months, weighted by everyone who flew")
