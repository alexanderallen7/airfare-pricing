"""Works out every number the README cites and puts it in the registry."""
from __future__ import annotations

import json

import numpy as np
import pandas as pd

from . import ahead as A
from . import bts, config, grade, models, saved, tables
from .results import Results, fmt_int, fmt_pct, fmt_points, fmt_signed, fmt_usd

BUILDING = [202509, 202510, 202511, 202512]
TEST = [202601 + i for i in range(9)]
WALK = config.TABLES / "walk.parquet"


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


def register_test(r: Results, d: pd.DataFrame, known: A.Known) -> dict:
    """The month-by-month test, the decision and the scores beside it. Returns the short version a saved forecast carries."""
    src, the = "report.register_test", grade.THE_MODEL
    test = d[d.month.isin(TEST)]
    if sorted(test.month.unique()) != TEST:
        raise ValueError("the test is missing a month")
    for month, g in d.groupby("month"):
        for m in models.METHODS:
            v = models.miss(g, m)
            if np.isfinite(v):
                r.add(f"test.{month}.{m}", v, fmt_pct(v, 2), src)
        r.add(f"test.{month}.groups", len(grade.graded(g)), fmt_int(len(grade.graded(g))), src)
        s = grade.other_scores(g, the)["signed"]
        r.add(f"test.{month}.signed", s, fmt_signed(s), src, "average signed miss of the model. Plus means it called fares too high")
    second = test[test.moved.notna()]
    for m in models.METHODS:
        if m != "moved":
            r.add(f"test.all.{m}", models.miss(test, m), fmt_pct(models.miss(test, m), 2), src, "January to September 2026")
        r.add(f"test.second.{m}", models.miss(second, m), fmt_pct(models.miss(second, m), 2), src, "August and September 2026")
    r.add("test.all.groups", len(grade.graded(test)), fmt_int(len(grade.graded(test))), src)

    choice = grade.decide(test)
    for k in ("last_month", "moved", "check"):
        c = choice[k]
        r.add(f"decision.{k}.gap", c["gap"], fmt_points(-c["gap"]), "grade.decide", "how much smaller the model's miss is")
        r.add(f"decision.{k}.interval", [c["low"], c["high"]], f"{fmt_points(-c['high'])[:-7]} to {fmt_points(-c['low'])}", "grade.decide", f"95% interval over {c['airline_months']} airline-months")
        r.add(f"decision.{k}.airline_months", c["airline_months"], fmt_int(c["airline_months"]), "grade.decide")
    r.add("decision.adds", choice["adds"], "yes" if choice["adds"] else "no", "grade.decide", "whether the model beat both simple rules")
    won = sum(models.miss(g, the) < models.miss(g, "last_month") for _, g in test.groupby("month"))
    r.add("decision.months_won", won, f"{won} of {len(TEST)}", src, "test months where the model's miss was smaller than last month's fare gave")

    for m in ("last_month", the):
        o = grade.other_scores(test, m)
        r.add(f"scores.{m}.dollars", o["dollars"], fmt_usd(o["dollars"], 2), "grade.other_scores", "average miss in dollars")
        r.add(f"scores.{m}.within10", o["within10"], fmt_pct(o["within10"], 0), "grade.other_scores", "passengers in groups called within 10%")
    v = grade.unavoidable(test, known)
    r.add("scores.unavoidable", v, fmt_pct(v), "grade.unavoidable", "the miss a perfect forecast would still have, because each average is a sample")

    h = grade.held(d, the, TEST)
    every = float(np.average(h.held, weights=h.groups))
    r.add("ranges.held", every, fmt_pct(every, 0), "grade.held", "made to hold 80%")
    for m, v in h.held.items():
        r.add(f"ranges.{m}", float(v), fmt_pct(v, 0), "grade.held")
    r.add("ranges.worst", float(h.held.min()), fmt_pct(h.held.min(), 0), "grade.held")
    r.add("ranges.best", float(h.held.max()), fmt_pct(h.held.max(), 0), "grade.held")

    g = grade.graded(test)
    for airline, x in g.groupby("airline"):
        if len(x) >= 500:
            r.add(f"airline.{airline}.model", models.miss(x, the), fmt_pct(models.miss(x, the)), src, f"{len(x):,} groups")
            r.add(f"airline.{airline}.last_month", models.miss(x, "last_month"), fmt_pct(models.miss(x, "last_month")), src)
    return {"months": [TEST[0], TEST[-1]], "miss": {m: round(models.miss(test, m), 4) for m in ("last_month", the)},
            "miss_august_september": {m: round(models.miss(second, m), 4) for m in ("last_month", "moved", the)}, "beat_both_simple_rules": choice["adds"], "ranges_held": round(every, 3)}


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


def register_forecast(r: Results, month: int) -> None:
    src, k = "saved.write", f"forecast.{month}"
    d = json.loads((saved.folder(month) / "record.json").read_text(encoding="utf-8"))
    f = pd.read_csv(saved.folder(month) / "forecast.csv")
    r.add(f"{k}.groups", len(f), fmt_int(len(f)), src, "one airline, one route, one booking window")
    r.add(f"{k}.airlines", int(f.airline.nunique()), str(f.airline.nunique()), src)
    routes = len(f[["airport_1", "airport_2"]].drop_duplicates())
    r.add(f"{k}.routes", routes, fmt_int(routes), src, "airport pairs")
    r.add(f"{k}.sha256", d["sha256"], d["sha256"], src)
    r.add(f"{k}.saved_at", d["saved_at"], d["saved_at"], src)
    r.add(f"{k}.method", d["method"], d["method"], src)
    for name, s in d["summary"].items():
        key = {"all": "all", "0-21 days": "late", "22-90 days": "middle", "91+ days": "early"}[name]
        r.add(f"{k}.{key}.last_month", s["fare_last_month"], fmt_usd(s["fare_last_month"]), src, "weighted by last month's passengers")
        r.add(f"{k}.{key}.fare", s["forecast"], fmt_usd(s["forecast"]), src, "weighted by last month's passengers")
        r.add(f"{k}.{key}.change", s["change"], fmt_signed(s["change"]), src)
