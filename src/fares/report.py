"""Works out every number the README cites and puts it in the registry."""
from __future__ import annotations

import json

import numpy as np
import pandas as pd

from . import ahead as A
from . import bts, config, demand, grade, models, normal, outside, planner, rivals, saved, simulate, tables, windows
from .results import Results, fmt_int, fmt_pct, fmt_points, fmt_signed, fmt_usd

BUILDING = [202509, 202510, 202511, 202512]
TEST = [202601 + i for i in range(9)]
WALKS = {"first": config.TABLES / "walk.parquet", "clean": config.TABLES / "walk_clean.parquet"}      # the test on each table of fares
ROUTES = config.ROOT / "results" / "routes_against_normal.csv"
BY_DOLLARS = config.ROOT / "results" / "routes_by_dollars.csv"
TOP_DOLLARS = 100
SIMULATION = config.ROOT / "results" / "simulation.json"          # the settings and answers the browser is checked against
FLIGHTS = 20000
NAMES = {"AA": "American", "AS": "Alaska", "B6": "JetBlue", "DL": "Delta", "F9": "Frontier", "G4": "Allegiant", "MX": "Breeze", "NK": "Spirit", "SY": "Sun Country",
         "UA": "United", "WN": "Southwest", "XP": "Avelo"}
PLACES = {"AUS": "Austin", "BRD": "Brainerd, Minn.", "FLL": "Fort Lauderdale", "GUM": "Guam", "HNL": "Honolulu", "HSV": "Huntsville", "IAD": "Washington Dulles", "ILM": "Wilmington, N.C.",
          "JFK": "New York JFK", "LAX": "Los Angeles", "SFO": "San Francisco", "EWR": "Newark", "ATL": "Atlanta", "DTW": "Detroit", "LAS": "Las Vegas", "MSP": "Minneapolis", "OGS": "Ogdensburg, N.Y.", "ONT": "Ontario, Calif.", "PPG": "Pago Pago, American Samoa", "SAN": "San Diego", "SJU": "San Juan",
          "SNA": "Orange County", "STS": "Santa Rosa", "STX": "St. Croix", "TPA": "Tampa"}                    # the airports the README names


def register_data(r: Results, counts: pd.DataFrame) -> None:
    src = "report.register_data"
    g = counts.groupby("why")[["tickets", "dollars"]].sum()
    total = int(g.tickets.sum())
    r.add("data.tickets", total, fmt_int(total), src, "tickets in the newest release of each month")
    r.add("data.tickets_millions", total, f"{total / 1e6:.0f} million", src)
    r.add("data.months", int(counts.month.nunique()), str(counts.month.nunique()), src, "July 2025 to September 2026")
    names = {"kept": "kept", "more than a one-way or a round trip on one airline": "connections", "under $15 each way": "awards", "marked in DollarCred": "marked",
             "a stop on the way": "stops", "tax is the whole price": "tax_only", "no amount": "no_amount", "an unknown booking window": "unknown_window"}
    if set(g.index) - set(names):
        raise ValueError(f"a reason with no name: {set(g.index) - set(names)}")
    for why, name in names.items():
        n = int(g.tickets.get(why, 0))
        r.add(f"data.{name}", n, fmt_int(n), src, why)
        r.add(f"data.{name}_share", n / total, fmt_pct(n / total, 1 if n / total >= 0.001 else 3), src, why)
    k, m = g.loc["kept"], g.loc["marked in DollarCred"]
    without, back = k.dollars / k.tickets, (k.dollars + m.dollars) / (k.tickets + m.tickets)
    r.add("data.fare", float(without), fmt_usd(without), src, "average fare each way over the tickets kept")
    r.add("data.fare_with_marked", float(back), fmt_usd(back), src, "the same with the marked expensive tickets put back")


def register_test(r: Results, d: pd.DataFrame, known: A.Known, top: str) -> dict:
    """The month-by-month test on one table of fares, the decision and the scores beside it. `top` is `first` or `clean`.
    Returns the short version a saved forecast carries."""
    src, the = "report.register_test", grade.THE_MODEL
    test = d[d.month.isin(TEST)]
    if sorted(test.month.unique()) != TEST:
        raise ValueError("the test is missing a month")
    for month, g in d.groupby("month"):
        for m in models.METHODS:
            v = models.miss(g, m)
            if np.isfinite(v):
                r.add(f"{top}.test.{month}.{m}", v, fmt_pct(v, 2), src)
        r.add(f"{top}.test.{month}.groups", len(grade.graded(g)), fmt_int(len(grade.graded(g))), src)
        s = grade.other_scores(g, the)["signed"]
        r.add(f"{top}.test.{month}.signed", s, fmt_signed(s), src, "average signed miss of the model. Plus means it called fares too high")
    second = test[test.moved.notna()]
    for m in models.METHODS:
        if m != "moved":
            r.add(f"{top}.test.all.{m}", models.miss(test, m), fmt_pct(models.miss(test, m), 2), src, "January to September 2026")
        r.add(f"{top}.test.second.{m}", models.miss(second, m), fmt_pct(models.miss(second, m), 2), src, "August and September 2026")
    r.add(f"{top}.test.all.groups", len(grade.graded(test)), fmt_int(len(grade.graded(test))), src)

    choice = grade.decide(test)
    for k in ("last_month", "moved", "check"):
        c = choice[k]
        r.add(f"{top}.decision.{k}.gap", c["gap"], fmt_points(-c["gap"]), "grade.decide", "how much smaller the model's miss is")
        r.add(f"{top}.decision.{k}.interval", [c["low"], c["high"]], f"{fmt_points(-c['high'])[:-7]} to {fmt_points(-c['low'])}", "grade.decide", f"95% interval over {c['airline_months']} airline-months")
        r.add(f"{top}.decision.{k}.airline_months", c["airline_months"], fmt_int(c["airline_months"]), "grade.decide")
    r.add(f"{top}.decision.adds", choice["adds"], "yes" if choice["adds"] else "no", "grade.decide", "whether the model beat both simple rules")
    won = sum(models.miss(g, the) < models.miss(g, "last_month") for _, g in test.groupby("month"))
    r.add(f"{top}.decision.months_won", won, f"{won} of {len(TEST)}", src, "test months where the model's miss was smaller than last month's fare gave")

    x = grade.by_month(test, the, "last_month")
    r.add(f"{top}.months.last_month.lead", x["lead"], fmt_points(x["lead"]), "grade.by_month", "the model's lead over last month's fare, every month counting the same")
    r.add(f"{top}.months.last_month.interval", [x["low"], x["high"]], f"{fmt_points(x['low'])[:-7]} to {fmt_points(x['high'])}", "grade.by_month", f"95% interval with each of the {len(x['each'])} months as one observation")
    for m, v in grade.by_month(test, the, "moved")["each"].items():
        r.add(f"{top}.months.moved.{m}", v, fmt_points(v), "grade.by_month", "the model's lead over the moved fare in one month")
    level = [abs(grade.other_scores(g, the)["signed"]) for _, g in test.groupby("month")]
    r.add(f"{top}.scores.level", float(np.mean(level)), fmt_pct(np.mean(level)), src, "how far off the model's average over all tickets was in a typical test month, either way")
    r.add(f"{top}.scores.level_recent", float(max(level[-3:])), fmt_pct(max(level[-3:])), src, "the furthest off it was in July, August and September 2026")

    for m in ("last_month", the):
        o = grade.other_scores(test, m)
        r.add(f"{top}.scores.{m}.dollars", o["dollars"], fmt_usd(o["dollars"], 2), "grade.other_scores", "average miss in dollars")
        r.add(f"{top}.scores.{m}.within10", o["within10"], fmt_pct(o["within10"], 0), "grade.other_scores", "passengers in groups called within 10%")
    v = grade.unavoidable(test, known)
    r.add(f"{top}.scores.unavoidable", v, fmt_pct(v), "grade.unavoidable", "the miss a perfect forecast would still have, because each average is a sample")

    h = grade.held(d, the, TEST)
    every = float(np.average(h.held, weights=h.groups))
    r.add(f"{top}.ranges.held", every, fmt_pct(every, 0), "grade.held", "made to hold 80%")
    for m, v in h.held.items():
        r.add(f"{top}.ranges.{m}", float(v), fmt_pct(v, 0), "grade.held")
    r.add(f"{top}.ranges.worst", float(h.held.min()), fmt_pct(h.held.min(), 0), "grade.held")
    r.add(f"{top}.ranges.best", float(h.held.max()), fmt_pct(h.held.max(), 0), "grade.held")

    g = grade.graded(test)
    for airline, x in g.groupby("airline"):
        if len(x) >= 500:
            r.add(f"{top}.airline.{airline}.model", models.miss(x, the), fmt_pct(models.miss(x, the)), src, f"{len(x):,} groups")
            r.add(f"{top}.airline.{airline}.last_month", models.miss(x, "last_month"), fmt_pct(models.miss(x, "last_month")), src)
    return {"months": [TEST[0], TEST[-1]], "miss": {m: round(models.miss(test, m), 4) for m in ("last_month", the)},
            "miss_august_september": {m: round(models.miss(second, m), 4) for m in ("last_month", "moved", the)}, "beat_both_simple_rules": choice["adds"], "ranges_held": round(every, 3)}


OTHER_WEIGHTS = {"no_route_past": (1.0, 0.0), "half": (0.5, 0.0), "all": (1.0, 1.0), "none": (0.0, 0.0)}      # on the airline's difference and the route's surprise a year earlier


def register_weights(r: Results, walks: dict[str, pd.DataFrame]) -> None:
    """How August and September 2026 come out with other values for the two weights set by judgment (amendment 30)."""
    for name, d in walks.items():
        airline, past = OTHER_WEIGHTS[name]
        v = models.miss(d[d.moved.notna()], grade.THE_MODEL)
        r.add(f"clean.weights.{name}", v, fmt_pct(v, 2), "models.with_weights", f"August and September 2026 with {airline} on the airline's difference a year earlier and {past} on the route's, in place of {A.START_AIRLINE} and {A.START_PAST}")


def register_no_index(r: Results, d: pd.DataFrame) -> None:
    """The test with the two price indexes taken out (amendment 8)."""
    for name, months in (("all", TEST), ("second", TEST[-2:])):
        v = models.miss(d[d.month.isin(months)], grade.THE_MODEL)
        r.add(f"clean.no_index.{name}", v, fmt_pct(v, 2), "models.walk", "the model's miss without the two price indexes")


def register_reissues(r: Results) -> None:
    """How far the average fares moved between an early release of a month and its newest one."""
    src = "report.register_reissues"
    new = tables.on_record()
    old = {}
    for p in config.RELEASES.glob("DB1C*.json"):
        x = bts.parse_name(json.loads(p.read_text(encoding="utf-8"))["file"])
        if x.number < new[x.month].number and (x.month not in old or x.number < old[x.month].number):
            old[x.month] = x
    moved = []
    for month, x in sorted(old.items()):
        a, b = (pd.read_parquet(tables.paths(y)[0]).set_index(A.KEY) for y in (x, new[month]))
        j = a[a.pax >= A.MIN_LAST][["fare"]].join(b[b.pax >= A.MIN_GRADE][["fare", "pax"]], rsuffix="_new", how="inner")
        v = float(np.average((j.fare / j.fare_new - 1).abs(), weights=j.pax))
        moved.append(v)
        r.add(f"reissues.{month}", v, fmt_pct(v, 2), src, f"release {x.number} against release {new[month].number}, {len(j):,} groups")
    r.add("reissues.months", len(moved), str(len(moved)), src)
    r.add("reissues.largest", max(moved), fmt_pct(max(moved), 2), src, "the largest of those months")


def register_forecast(r: Results, name: str) -> None:
    src, k = "saved.write", f"forecast.{name}"
    d = json.loads((saved.folder(name) / "record.json").read_text(encoding="utf-8"))
    f = pd.read_csv(saved.folder(name) / "forecast.csv")
    r.add(f"{k}.groups", len(f), fmt_int(len(f)), src, "one airline, one route, one booking window")
    r.add(f"{k}.airlines", int(f.airline.nunique()), str(f.airline.nunique()), src)
    routes = len(f[["airport_1", "airport_2"]].drop_duplicates())
    r.add(f"{k}.routes", routes, fmt_int(routes), src, "airport pairs")
    r.add(f"{k}.sha256", d["sha256"], d["sha256"], src)
    r.add(f"{k}.saved_at", d["saved_at"], d["saved_at"], src)
    r.add(f"{k}.method", d["method"], d["method"], src)
    late = f[(f.airline == "F9") & (f.booking_window == "0-21 days")]
    v = float(np.average(late.forecast, weights=late.passengers_last_month))
    r.add(f"{k}.frontier_late", v, fmt_usd(v), src, "Frontier, bought 0 to 21 days ahead")
    for part, s in d["summary"].items():
        key = {"all": "all", "0-21 days": "late", "22-90 days": "middle", "91+ days": "early"}[part]
        r.add(f"{k}.{key}.last_month", s["fare_last_month"], fmt_usd(s["fare_last_month"]), src, "weighted by last month's passengers")
        r.add(f"{k}.{key}.fare", s["forecast"], fmt_usd(s["forecast"]), src, "weighted by last month's passengers")
        r.add(f"{k}.{key}.change", s["change"], fmt_signed(s["change"]), src)


def register_near_zero(r: Results, counts: pd.DataFrame, zeros: pd.DataFrame, fares: pd.DataFrame, before: pd.DataFrame) -> None:
    """The near-zero fares left out of the clean table: which airlines they are at, and what they did to Frontier's late fares."""
    src, month = "report.register_near_zero", TEST[-1]
    n = counts.groupby("why").tickets.sum()
    r.add("clean.kept", int(n["kept"]), fmt_int(n["kept"]), src, "tickets in the clean table")
    r.add("near_zero.tickets", int(zeros.pax.sum()), fmt_int(zeros.pax.sum()), src, "the airline's own part is under $1 each way, and the whole price is $15 or more")
    if int(zeros.pax.sum()) != int(n["a near-zero fare"]):
        raise ValueError("the near-zero counts do not add up")
    exact = int(zeros[zeros.exactly_zero].pax.sum())
    r.add("near_zero.exactly_zero", exact, fmt_int(exact), src, "the airline's own part is nothing. The first table leaves these out too")
    r.add("near_zero.new", int(zeros.pax.sum()) - exact, fmt_int(zeros.pax.sum() - exact), src, "above nothing and under $1. Only the clean table leaves these out")
    for a, g in zeros.groupby("airline"):
        if a in NAMES and g.pax.sum() >= 100:
            r.add(f"near_zero.{a}.all", int(g.pax.sum()), fmt_int(g.pax.sum()), src, NAMES[a])
            r.add(f"near_zero.{a}.new", int(g[~g.exactly_zero].pax.sum()), fmt_int(g[~g.exactly_zero].pax.sum()), src, f"{NAMES[a]}, above nothing and under $1")
    delta = int(zeros[(zeros.airline == "DL") & (zeros.month == month)].pax.sum())
    r.add("near_zero.DL.last_month", delta, fmt_int(delta), src, f"Delta in {month}. Nearly all are round trips that paid every flat tax")
    late = lambda d: d[(d.airline == "F9") & (d.win == "21AP") & (d.month == month)]                            # noqa: E731
    old, new = late(before), late(fares)
    share = 1 - new.pax.sum() / old.pax.sum()
    r.add("near_zero.frontier_late_share", float(share), fmt_pct(share, 0), src, f"of Frontier's late tickets in {month}")
    for name, d in (("with", old), ("without", new)):
        v = float(np.average(d.fare, weights=d.pax))
        r.add(f"near_zero.frontier_late_fare_{name}", v, fmt_usd(v), src)


def register_normal(r: Results, d: pd.DataFrame) -> pd.DataFrame:
    """How well fares are predicted on routes the model has not seen, and the review list."""
    src, the = "report.register_normal", normal.THE_MODEL
    score = d[d.month.isin(normal.SCORE)]
    for m in normal.METHODS:
        r.add(f"normal.{m}", normal.miss(score, m), fmt_pct(normal.miss(score, m)), "normal.miss", "average miss on unseen routes, January to September 2026")
        early = normal.miss(d[d.month.isin(normal.CHOOSE)], m)
        r.add(f"normal.2025.{m}", early, fmt_pct(early), "normal.miss", "July to December 2025, used to choose")
    c = normal.compare(d, the)
    r.add("normal.gap", c["gap"], fmt_points(-c["gap"], 1), "normal.compare", "how much smaller the model's miss is than the curve's")
    r.add("normal.interval", [c["low"], c["high"]], f"{fmt_points(-c['high'], 1)[:-7]} to {fmt_points(-c['low'], 1)}", "normal.compare", "95% interval from redrawing whole routes")
    r.add("normal.adds", c["better"], "yes" if c["better"] else "no", "normal.compare")
    r.add("normal.routes", c["routes"], fmt_int(c["routes"]), "normal.compare", "airport pairs")

    v = normal.review(d, the)
    listed = v[v["rank"] <= normal.LISTED]
    r.add("review.compared", len(v), fmt_int(len(v)), "normal.review", "airline and route, July to September 2026")
    r.add("review.listed", len(listed), fmt_int(len(listed)), "normal.review")
    r.add("review.airlines", int(v.airline.nunique()), str(v.airline.nunique()), "normal.review")
    typical = np.log1p(v.gap).abs().groupby(v.airline).median()
    for a, x in typical.items():
        r.add(f"review.{a}.typical", float(np.expm1(x)), fmt_pct(np.expm1(x), 0), src, "half of the airline's routes are closer to normal than this")
    old = listed.dropna(subset=["gap_year_ago"])
    same = float((np.sign(old.gap) == np.sign(old.gap_year_ago)).mean())
    r.add("review.same_side", same, fmt_pct(same, 0), src, "listed routes on the same side of normal in the same months of 2025, of those with a number then")
    r.add("review.no_year_ago", len(listed) - len(old), fmt_int(len(listed) - len(old)), src, "listed routes with too few passengers a year earlier, or none")
    for t in v[v["rank"] == 1].itertuples():
        k = f"review.{t.airline}.first"
        r.add(f"{k}.route", f"{t.a}-{t.b}", f"{PLACES.get(t.a, t.a)} to {PLACES.get(t.b, t.b)}", "normal.review", f"{NAMES[t.airline]}, {t.a} and {t.b}")
        r.add(f"{k}.fare", float(t.fare), fmt_usd(t.fare), "normal.review")
        r.add(f"{k}.normal", float(t.normal_fare), fmt_usd(t.normal_fare), "normal.review")
        r.add(f"{k}.gap", float(t.gap), fmt_signed(t.gap, 0), "normal.review")
        r.add(f"{k}.passengers", float(t.passengers), fmt_int(round(t.passengers, -2)), "normal.review", "estimated, July to September 2026")
        r.add(f"{k}.year_ago", None if pd.isna(t.gap_year_ago) else float(t.gap_year_ago), "none" if pd.isna(t.gap_year_ago) else fmt_signed(t.gap_year_ago, 0), "normal.review", "the gap in the same months of 2025")
    v["rank_by_dollars"] = v.dollars.abs().rank(ascending=False, method="first").astype(int)
    top = v[v.rank_by_dollars <= TOP_DOLLARS]
    r.add("review.top_dollars", len(top), fmt_int(len(top)), src, "routes furthest from normal in dollars, over every airline")
    r.add("review.top_dollars_marked", int((top["rank"] <= normal.LISTED).sum()), fmt_int((top["rank"] <= normal.LISTED).sum()), src, "of those, also on the percentage list")
    for t in top[top.rank_by_dollars <= 5].itertuples():
        k = f"review.dollars.{t.rank_by_dollars}"
        r.add(f"{k}.route", f"{t.a}-{t.b}", f"{PLACES.get(t.a, t.a)} to {PLACES.get(t.b, t.b)}", "normal.review", f"{t.a} and {t.b}")
        r.add(f"{k}.airline", t.airline, NAMES[t.airline], "normal.review")
        r.add(f"{k}.fare", float(t.fare), fmt_usd(t.fare), "normal.review")
        r.add(f"{k}.normal", float(t.normal_fare), fmt_usd(t.normal_fare), "normal.review")
        r.add(f"{k}.gap", float(t.gap), fmt_signed(t.gap, 0), "normal.review")
        r.add(f"{k}.dollars", float(t.dollars), ("-" if t.dollars < 0 else "+") + f"${abs(t.dollars) / 1e6:.1f} million", "normal.review", "estimated, July to September 2026")
    out = pd.DataFrame({"airline": v.airline, "rank": v["rank"], "rank_by_dollars": v.rank_by_dollars, "airport_1": v.a, "airport_2": v.b, "miles": v.miles.round().astype(int), "airlines_on_route": v.airlines.round().astype(int),
                        "passengers_estimated": v.passengers.round().astype(int), "fare": v.fare, "normal_fare": v.normal_fare, "gap": v.gap, "gap_0_21_days": v.gap_21AP, "gap_22_90_days": v.gap_2290,
                        "gap_91_or_more_days": v.gap_91UP, "gap_year_ago": v.gap_year_ago, "dollars_from_normal": v.dollars.round().astype(int), "worth_a_look": v["rank"] <= normal.LISTED})
    out = out.round({"fare": 2, "normal_fare": 2} | {c: 5 for c in out if c.startswith("gap")})
    config.save_text(ROUTES, out.to_csv(index=False, lineterminator="\n"))
    config.save_text(BY_DOLLARS, out[out.rank_by_dollars <= TOP_DOLLARS].sort_values("rank_by_dollars").to_csv(index=False, lineterminator="\n"))
    return v


def register_windows(r: Results, fares: pd.DataFrame, flows: pd.DataFrame, t100: pd.DataFrame, con) -> None:
    """Late fares against middle ones at every airline, and the checks on Allegiant."""
    src = "report.register_windows"
    p = windows.pairs(fares[fares.airline.isin(NAMES)])
    late = windows.by(p, "airline")
    rest = late.gap.drop("G4")
    r.add("late.others", len(rest), str(len(rest)), src, "airlines other than Allegiant")
    r.add("late.others_low", float(rest.min()), fmt_pct(rest.min(), 0), src, "the smallest of their gaps")
    r.add("late.others_high", float(rest.max()), fmt_pct(rest.max(), 0), src, "the largest")
    r.add("late.G4.less", float(-late.gap["G4"]), fmt_pct(-late.gap["G4"], 0), src)
    for a, x in late.iterrows():
        r.add(f"late.{a}.gap", float(x.gap), fmt_signed(x.gap, 0), "windows.gap", f"late fares against middle ones on the same {int(x.cells):,} routes and months")
        r.add(f"late.{a}.lower", float(x.lower), fmt_pct(x.lower, 0), "windows.gap", "share of routes and months where the late fare was lower")
    kinds = windows.pairs(windows.ticket_kinds(flows[flows.airline.isin(set(NAMES) - {"G4"})]), "one_way")
    for one, x in windows.by(kinds, "one_way").iterrows():
        r.add(f"late.kind.{'one_way' if one else 'round_trip'}", float(x.gap), fmt_pct(x.gap, 0), "windows.gap", f"late fares against middle ones at those airlines, on this kind of ticket alone. {int(x.cells):,} routes and months")
    g = p[p.airline == "G4"]
    for m, x in windows.by(g, "month").iterrows():
        r.add(f"allegiant.{m}.gap", float(x.gap), fmt_signed(x.gap, 0), "windows.gap")
    kinds = windows.pairs(windows.ticket_kinds(flows[flows.airline == "G4"]), "one_way")
    for one, x in windows.by(kinds, "one_way").iterrows():
        r.add(f"allegiant.{'one_way' if one else 'round_trip'}.gap", float(x.gap), fmt_signed(x.gap, 0), "windows.gap")
    full = windows.by_how_full(g, t100)
    for name, x in full.iterrows():
        r.add(f"allegiant.full.{name.split('%')[0]}", float(x.gap), fmt_signed(x.gap, 0), "windows.by_how_full", f"{name} of seats filled, {int(x.cells):,} routes and months")
    for w, x in windows.flat_tax(con).iterrows():
        r.add(f"allegiant.flat_tax.{w}", float(x.flat), fmt_usd(x.flat, 2), "windows.flat_tax", f"each way, middle of {int(x.tickets):,} tickets")
    m = windows.mix(fares, "G4", "AZA", "LSE", 202602)
    r.add("allegiant.new_route.late", float(m["21AP"]), fmt_pct(m["21AP"], 0), "windows.mix", "La Crosse to Mesa, February 2026. On sale 80 days before its first flight")
    r.add("allegiant.new_route.early", float(m["91UP"]), fmt_pct(m["91UP"], 0), "windows.mix")


def register_rehearsal(r: Results, month: int, table: str, g: dict) -> None:
    """The grading command tried on a month whose numbers were already out."""
    k = f"rehearsal.{month}.{table}"
    for m, name in (("forecast", "model"), ("fare_last_month", "last_month"), ("rule_last_month_moved", "moved")):
        r.add(f"{k}.{name}", g["miss"][m], fmt_pct(g["miss"][m], 2), "grading.score", f"{month} forecast from what was public the day before, graded on {g['graded']:,} groups")
    r.add(f"{k}.graded", g["graded"], fmt_int(g["graded"]), "grading.score", f"of {g['forecasts']:,} forecasts")


def register_grades(r: Results, grades: list[dict]) -> None:
    for g in grades:
        s, k = g["first_release"], f"grade.{g['name']}"
        for m, name in (("forecast", "model"), ("fare_last_month", "last_month"), ("rule_last_month_moved", "moved")):
            r.add(f"{k}.{name}", s["miss"][m], fmt_pct(s["miss"][m], 2), "grading.grade_one", f"first release of {g['month']}, {g['table']} table")
        r.add(f"{k}.graded", s["graded"], fmt_int(s["graded"]), "grading.grade_one")
        r.add(f"{k}.ranges_held", s["ranges_held"], fmt_pct(s["ranges_held"], 0), "grading.grade_one", "made to hold 80%")


def register_demand(r: Results, month: pd.DataFrame, year: pd.DataFrame, share: pd.Series, flown: pd.DataFrame) -> None:
    """The response to price: what each instrument gave, and why none of it is used."""
    src = "demand.fit"
    fmt = lambda v: f"{v:.2f}" if abs(v) < 100 else fmt_int(v)                                               # noqa: E731
    f_text = lambda v: f"{v:.1f}" if v >= 0.1 else f"{v:.2f}"                                               # noqa: E731
    used = 0
    for w, name in demand.WINDOW.items():
        d, y = month[month.win == w], year[year.win == w]
        past = [demand.earlier_years(d, flown, k) for k in (1, 2)]
        with_share = lambda q: q.assign(share=q.fuel * 1000 / share.reindex(pd.MultiIndex.from_frame(q[["a", "b"]])).to_numpy()).dropna(subset=["share"])      # noqa: E731
        fits = {"plain": demand.fit(d, None), "fuel": demand.fit(d, ["fuel"]), "rivals": demand.fit(d, ["rivals"]), "both": demand.fit(d, ["fuel", "rivals"]),
                "year": demand.fit(y, ["fuel"]), "share": demand.fit(with_share(d), ["share"])}
        for kind, e in fits.items():
            k = f"demand.{name}.{kind}"
            r.add(k, float(e["b"]), fmt(e["b"]), src, f"percent change in passengers for a 1% higher fare. {e['rows']:,} changes on {e['routes']:,} routes")
            r.add(f"{k}.interval", [float(e["low"]), float(e["high"])], f"{fmt(e['low'])} to {fmt(e['high'])}", src, "95%")
            if "F" in e:
                r.add(f"{k}.F", e["F"], f_text(e["F"]), src, "strength of the instrument. The plan asks for 10")
        v = demand.verdict(w, fits["fuel"], past)
        used += v["used"]
        r.add(f"demand.{name}.used", v["used"], "yes" if v["used"] else "no", "demand.verdict", "; ".join(v["why"]))
        r.add(f"demand.{name}.changes", fits["fuel"]["rows"], fmt_int(fits["fuel"]["rows"]), src, "changes from one month to the next")
        for kind in ("year", "share"):
            extra = demand.verdict(w, fits[kind], [])
            r.add(f"demand.{name}.{kind}.used", extra["used"], "yes" if extra["used"] else "no", "demand.verdict", "added after the first result; " + "; ".join(extra["why"]))
    r.add("demand.windows_used", used, fmt_int(used), "demand.verdict", "of three windows")
    fuel = outside.wide().fuel
    for m in (202601, 202604):
        r.add(f"demand.fuel.{m}", float(fuel[m]), fmt_usd(fuel[m], 2), "outside.wide", "jet fuel, a gallon")


def flight_settings(fares: pd.DataFrame, t100: pd.DataFrame) -> dict:
    """The simulated flight, from the last twelve months: average plane, how full, average fare and mix of windows."""
    last = sorted(fares.month.unique())[-12:]
    f, t = fares[fares.month.isin(last)], t100[t100.month.isin(last)]
    g = f.assign(x=f.fare * f.pax).groupby("win")[["x", "pax"]].sum().reindex(["91UP", "2290", "21AP"])
    return {"months": [int(last[0]), int(last[-1])], "seats": int(round(t.seats.sum() / t.flights.sum())), "full": round(float(t.flown.sum() / t.seats.sum()), 4),
            "fares": [round(float(x), 2) for x in g.x / g.pax], "mix": [round(float(x), 4) for x in g.pax / g.pax.sum()]}


def register_simulation(r: Results, fares: pd.DataFrame, t100: pd.DataFrame) -> dict:
    """Three ways to set the fare on one made-up flight, in the three cases of sensitivity."""
    src, out = "simulate.solve", flight_settings(fares, t100)
    r.add("sim.seats", out["seats"], fmt_int(out["seats"]), "report.flight_settings", f"average seats on a domestic flight, {out['months'][0]} to {out['months'][1]}")
    r.add("sim.full", out["full"], fmt_pct(out["full"], 0), "report.flight_settings", "of seats filled on the average domestic flight")
    for w, (name, _) in enumerate(simulate.WINDOWS):
        r.add(f"sim.{name}.fare", out["fares"][w], fmt_usd(out["fares"][w]), "report.flight_settings", "average fare paid in the window")
        r.add(f"sim.{name}.mix", out["mix"][w], fmt_pct(out["mix"][w], 0), "report.flight_settings", "share of passengers in the window")
    out["cases"] = {}
    for case, sensitivity in simulate.CASES.items():
        buyers = simulate.set_buyers(out["seats"], out["fares"], out["mix"], sensitivity, out["full"])
        f = simulate.Flight(out["seats"], tuple(out["fares"]), buyers, sensitivity)
        s = simulate.solve(f)
        got = simulate.play(f, {"today": simulate.as_table(f, f.fares), "fixed": simulate.as_table(f, s["fixed"]["fares"]), "ladder": simulate.as_table(f, s["ladder"]["fares"]), "seats": f.grid[s["seats"]["prices"]]}, FLIGHTS)
        one = {"sensitivity": sensitivity, "buyers": buyers, "rules": {}}
        for rule in simulate.RULES:
            k, x, y = f"sim.{case}.{rule}", got["revenue"][rule], got["seats"][rule]
            a = s[rule]
            r.add(f"{k}.revenue", a["revenue"], fmt_usd(a["revenue"]), src, "simulated: average revenue from one flight")
            r.add(f"{k}.full", a["seats"] / f.seats, fmt_pct(a["seats"] / f.seats, 0), src, "simulated: average share of seats sold")
            lo, hi = np.quantile(x, [0.1, 0.9])
            r.add(f"{k}.range", [float(lo), float(hi)], f"{fmt_usd(lo)} to {fmt_usd(hi)}", "simulate.play", f"simulated: the middle 80% of {FLIGHTS:,} flights")
            r.add(f"{k}.sold_out", float((y == f.seats).mean()), fmt_pct((y == f.seats).mean(), 0), "simulate.play", "simulated: flights that sold every seat")
            fares_ = a.get("fares")
            if fares_:
                r.add(f"{k}.fares", list(fares_), fmt_usd(fares_[0]) if rule == "fixed" else ", ".join(fmt_usd(v) for v in fares_), src, "early, middle and late")
            one["rules"][rule] = {"revenue": a["revenue"], "seats": a["seats"], "fares": fares_, "low": float(lo), "high": float(hi)}
        for rule, base in (("fixed", "today"), ("ladder", "today"), ("seats", "today"), ("ladder", "fixed"), ("seats", "ladder"), ("seats", "fixed")):
            gain = s[rule]["revenue"] / s[base]["revenue"] - 1
            r.add(f"sim.{case}.{rule}_over_{base}", gain, fmt_signed(gain), src, "simulated: average revenue")
        one["prices_sum"] = int(s["seats"]["prices"].sum())
        out["cases"][case] = one
    config.save_text(SIMULATION, json.dumps(out, indent=1) + "\n")
    return out


RIVALS = config.ROOT / "results" / "rivals.json"                    # month-by-month gaps, for the charts
WINDOW_NAMES = {"late": ("21AP",), "middle": ("2290",), "early": ("91UP",), "ahead": ("2290", "91UP")}


def _pick(parts: list, windows: tuple[str, ...], outcomes: list[str]) -> list:
    """One pair of tables for each cohort and window, with the rows that have every outcome."""
    out = []
    for t, c in parts:
        for w in windows:
            x, y = t[t.win == w], c[c.win == w]
            out.append((x[x[outcomes].notna().all(axis=1)], y[y[outcomes].notna().all(axis=1)]))
    return [(x, y) for x, y in out if len(x)]


def _average(job) -> tuple:
    key, parts, outcomes = job
    return key, rivals.average(parts, outcomes)


def register_rivals(r: Results, fares: pd.DataFrame, flows: pd.DataFrame, t100: pd.DataFrame, cities: pd.Series, operators: pd.DataFrame, sold: pd.DataFrame, pool) -> None:
    """Other airlines' fares after a rival came, after one left, and after Spirit stopped flying."""
    src = "rivals.average"
    pct = lambda v: float(np.exp(v) - 1)                                                                       # noqa: E731
    traits, on = normal.traits(fares, flows, t100, cities), rivals.on_route(fares)
    events = rivals.find_events(on)
    events["seasonal"] = rivals.seasonal(events, operators, sold)
    which = {(e.kind, e.month, e.a, e.b): e.seasonal for e in events.itertuples()}
    groups = rivals.cohorts(fares, traits, events, on, cities)
    sets = {}
    for kind, word in (("entry", "new"), ("exit", "lasting")):
        every = [(k, g, t, c) for (k, g), (t, c) in groups.items() if k == kind]
        sets[kind] = [(t, c) for _, _, t, c in every]
        for name, want in ((word, False), ("seasonal", True)):
            sets[f"{name}_{kind}"] = [(t[[which[k, g, a, b] == want for a, b in zip(t.a, t.b)]], c) for k, g, t, c in every]
    whole, whole_traits = rivals.whole_routes(fares, traits)
    sets["spirit"] = [rivals.spirit_rows(fares, traits, on, cities)]
    sets["spirit_low_fares"] = [rivals.spirit_rows(fares, traits, on, cities, "p10")]
    sets["spirit_route"] = [rivals.spirit_rows(whole, whole_traits, on, cities)]
    sets["spirit_travelers"] = [rivals.spirit_rows(whole, whole_traits, on, cities, "travelers")]
    summer = [f"y{m}" for m in rivals.SUMMER_26]
    jobs = []
    for s, parts in sets.items():
        spirit = s.startswith("spirit")
        for w, windows_ in WINDOW_NAMES.items():
            if w == "ahead" and s != "spirit":
                continue
            jobs.append(((s, w, "effect"), _pick(parts, windows_, ["effect"]), ["effect"]))
            jobs.append(((s, w, "earlier"), _pick(parts, windows_, ["earlier"]), ["earlier"]))
            months = [*(f"w{m}" for m in rivals.WINTER), *summer] if spirit else [f"m{k}" for k in range(-6, 6)]
            if s in ("spirit", "new_entry"):
                jobs += [((s, w, m), _pick(parts, windows_, [m]), [m]) for m in months]
    path: dict = {}
    for (s, w, o), got in pool.map(_average, jobs):
        e, k = got[o], f"rivals.{s}.{w}"
        if o in ("effect", "earlier"):
            k += "" if o == "effect" else ".earlier"
            what = "beyond the comparison routes" if o == "effect" else "the same gap before the change"
            r.add(k, pct(e["b"]), fmt_signed(pct(e["b"])), src, f"{what}. {e['rows']:,} rows on {e['routes']:,} routes, against {e['compared_with']:,}")
            r.add(f"{k}.interval", [pct(e["low"]), pct(e["high"])], f"{fmt_signed(pct(e['low']))} to {fmt_signed(pct(e['high']))}", src, "95%, from 500 redraws of whole routes")
            if o == "effect":
                r.add(f"{k}.clear", e["low"] > 0 or e["high"] < 0, "yes" if e["low"] > 0 or e["high"] < 0 else "no", src, "the interval leaves out zero")
                r.add(f"{k}.routes", e["routes"], fmt_int(e["routes"]), src, "routes that changed")
            else:
                r.add(f"{k}.routes", e["routes"], fmt_int(e["routes"]), src, "routes this check could use")
                r.add(f"{k}.together", e["low"] <= 0 <= e["high"], "yes" if e["low"] <= 0 <= e["high"] else "no", src, "the groups moved together before the change")
        else:
            path.setdefault(s, {}).setdefault(w, []).append({"at": int(o[1:]), "gap": round(pct(e["b"]), 5), "low": round(pct(e["low"]), 5), "high": round(pct(e["high"]), 5), "routes": e["routes"]})
            if o == "y202609":
                r.add(f"rivals.spirit.{w}.september", pct(e["b"]), fmt_signed(pct(e["b"])), src, f"September 2026 alone, against September 2025. {e['routes']} routes")
                r.add(f"rivals.spirit.{w}.september.interval", [pct(e["low"]), pct(e["high"])], f"{fmt_signed(pct(e['low']))} to {fmt_signed(pct(e['high']))}", src, "95%")
    for s, name in (("spirit", "spirit"), ("new_entry", "new_entry")):
        g = rivals.gap(_pick(sets[s], WINDOW_NAMES["late"], ["effect"]), _pick(sets[s], WINDOW_NAMES["ahead"], ["effect"]))
        r.add(f"rivals.{name}.late_less_early", g["b"], fmt_points(g["b"], 1), "rivals.gap", "late buyers' difference less that of everyone who bought 22 or more days ahead, in log points")
        r.add(f"rivals.{name}.late_less_early.interval", [g["low"], g["high"]], f"{_points(g['low'])} to {_points(g['high'])} points", "rivals.gap", "95%")
        r.add(f"rivals.{name}.late_less_early.clear", g["low"] > 0 or g["high"] < 0, "yes" if g["low"] > 0 or g["high"] < 0 else "no", "rivals.gap", "the interval leaves out zero")
    t, c = sets["spirit"][0]
    for w in ("late", "middle", "early"):
        for name, d in (("spirit_routes", t), ("other_routes", c)):
            d = d[(d.win == WINDOW_NAMES[w][0]) & d.effect.notna()]
            v = pct(np.average(d.effect, weights=d.pax))
            r.add(f"rivals.raw.{w}.{name}", v, fmt_signed(v, 0), "rivals.spirit_rows", "other airlines' fares, July to September 2026 against a year earlier, with nothing taken out")
    n = events.groupby(["kind", "seasonal"]).size()
    for (kind, s), v in n.items():
        r.add(f"rivals.count.{kind}.{'seasonal' if s else 'new' if kind == 'entry' else 'lasting'}", int(v), fmt_int(v), "rivals.find_events", "October 2025 to July 2026, before routes with too few passengers drop out")
    config.save_text(RIVALS, json.dumps(path, indent=1) + "\n")


def _points(v: float) -> str:
    return f"{v * 100:+.1f}"


PLANNER = config.ROOT / "results" / "planner.json"


def register_planner(r: Results, fares: pd.DataFrame) -> dict:
    """The noise in each airline's routes, and how big a test of a $5 higher price would have to be."""
    src, d = "planner.routes_needed", planner.by_route(fares)
    last = sorted(fares.month.unique())[-12:]
    f = fares[fares.month.isin(last)]
    out = {"carry": planner.CARRY, "airlines": {}, "example": {"dollars": 5, "weeks": 12}}
    enough = 0
    for a in sorted(NAMES):
        if a == rivals.SPIRIT:
            continue
        g, mine = d[d.airline == a], f[f.airline == a]
        late = mine.pax[mine.win == "21AP"].sum() / mine.pax.sum()
        fare = float(np.average(mine.fare, weights=mine.pax))
        one = {"name": NAMES[a], "fare": round(fare, 2), "routes": int(g[g.month.isin(last[-3:])].groupby(["a", "b"]).ngroups), "sensitivity": {c: round(float((1 - late) * e[0] + late * e[1]), 4) for c, e in simulate.CASES.items()}, "noise": {}}
        for o in planner.OUTCOMES:
            v = planner.spreads(g, o)
            one["noise"][o] = {c: [round(x, 8) for x in planner.fit_weeks(v, k)] for c, k in planner.CARRY.items()}
            r.add(f"planner.{a}.{o}.month", v[1] ** 0.5, fmt_pct(v[1] ** 0.5, 0), "planner.spreads", "typical change in one month between the airline's routes, beyond its average change")
        drop = one["sensitivity"]["middle"] * 5 / fare
        comes, drift = one["noise"]["passengers"]["half"]
        need = {k: planner.routes_needed(k, 12, drop, comes, drift, 0.5) for k in ("split", "switch")}
        r.add(f"planner.{a}.routes", one["routes"], fmt_int(one["routes"]), src, "routes with at least 100 sampled passengers in a month, July to September 2026")
        lost = 1 - float(np.exp(-drop))                                                               # `drop` is in logs, which is what the test measures
        r.add(f"planner.{a}.drop", lost, fmt_pct(lost), src, f"fewer passengers expected from a $5 higher price, on an average fare of {fmt_usd(fare)}")
        r.add(f"planner.{a}.split", need["split"], fmt_int(need["split"]), src, "routes for a plain split, 12 weeks before and 12 during")
        r.add(f"planner.{a}.switch", need["switch"], fmt_int(need["switch"]), src, "routes for a switchback over 12 weeks")
        enough += need["split"] <= one["routes"]
        one["example"] = {"drop": round(drop, 6), **need}
        out["airlines"][a] = one
    n = len(out["airlines"])
    r.add("planner.airlines", n, fmt_int(n), src, "airlines in the planner")
    r.add("planner.split_possible", enough, fmt_int(enough), src, "of those, with enough routes for the plain split")
    can = [a for a, x in out["airlines"].items() if x["example"]["switch"] <= x["routes"]]
    r.add("planner.switch_possible", len(can), fmt_int(len(can)), src, "of those, with enough routes for the switchback")
    config.save_text(PLANNER, json.dumps(out, indent=1) + "\n")
    return out
