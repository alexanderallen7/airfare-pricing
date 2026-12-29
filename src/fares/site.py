"""The website: templates in site/pages, filled from the registry and the files in results/, written to _site.

A template can use {{ key }} for a registered result and [[ name ]] for a table or chart made here. Nothing on a page
is typed in by hand, and the build stops if a key is missing. It needs no tickets, so it builds anywhere.
"""
from __future__ import annotations

import html
import json
import re
import shutil
from pathlib import Path

import numpy as np
import pandas as pd

from . import airports, config, grading, report, saved, sitedata
from .results import Results, fill, fmt_int, fmt_pct, fmt_signed, fmt_usd

SOURCE = config.ROOT / "site"
OUT = config.ROOT / "_site"
REPO = "https://github.com/alexanderallen7/airfare-pricing"
PAGES = (("index", "Home"), ("forecasts", "Forecasts"), ("routes", "Routes"), ("review", "Price review"), ("three-routes", "Three routes"), ("rivals", "Rivals"), ("simulator", "Simulator"), ("planner", "Test planner"), ("methods", "Methods"))
WINDOWS = {"late": "0 to 21 days", "middle": "22 to 90 days", "early": "91 days or more"}
TICKETS = "Source: Bureau of Transportation Statistics, Origin and Destination Survey (DB1C)"
BLOCK = re.compile(r"\[\[\s*([\w.\-]+)\s*\]\]")
esc = html.escape


# --------------------------------------------------------------------------------------------- small pieces
def table(heads: list[str], rows: list[list], left: tuple[int, ...] = (0,), attrs: list[str] | None = None, new: tuple[int, ...] = (), label: str = "", stack: tuple[int, ...] = ()) -> str:
    """A table. Cells are text already in the shape they're shown, and may hold markup. With `stack`, a phone gets one
    block for each row: those columns across the top, and every other number under its own heading."""
    if stack:
        return _stacked(_heads(heads, left), heads, rows, left, attrs, label, stack)
    cls = lambda i, extra="": (f' class="{" ".join(x for x in ("l" if i in left else "", extra) if x)}"' if i in left or extra else "")          # noqa: E731
    head = "".join(f'<th scope="col"{cls(i)}>{h}</th>' for i, h in enumerate(heads))
    body = "\n".join(f"<tr{' ' + attrs[n] if attrs else ''}>" + "".join(f"<td{cls(i, 'new' if i in new else '')}>{'' if c is None else c}</td>" for i, c in enumerate(row)) + "</tr>" for n, row in enumerate(rows))
    return f'<div class="scroll"><table{f" aria-label={chr(34)}{esc(label)}{chr(34)}" if label else ""}><thead><tr>{head}</tr></thead><tbody>\n{body}\n</tbody></table></div>'


def _heads(heads: list[str], left: tuple[int, ...]) -> str:
    return "".join(f'<th scope="col" role="columnheader" class="{"l" if i in left else "r"}">{h}</th>' for i, h in enumerate(heads))


def _stacked(th: str, heads: list[str], rows: list[list], left: tuple[int, ...], attrs: list[str] | None, label: str, stack: tuple[int, ...]) -> str:
    """The roles are written out because a phone's layout takes the table's own away."""
    body = []
    for n, row in enumerate(rows):
        cells = "".join(f'<td role="cell" class="{"l" if i in left else "r"}{" top" if i in stack else ""}" data-head="{esc(heads[i])}">{"" if c is None else c}</td>' for i, c in enumerate(row))
        body.append(f'<tr role="row"{" " + attrs[n] if attrs else ""}>{cells}</tr>')
    lines = "\n".join(body)
    return f'<div class="scroll"><table class="stack" role="table" aria-label="{esc(label)}"><thead role="rowgroup"><tr role="row">{th}</tr></thead><tbody role="rowgroup">\n{lines}\n</tbody></table></div>'


def chart(name: str, kind: str, spec: dict) -> str:
    data = json.dumps(spec, separators=(",", ":")).replace("</", "<\\/")
    return f'<div class="chart" data-chart="{kind}" data-spec="{name}"></div><script type="application/json" id="{name}">{data}</script>'


def figure(name: str, kind: str, spec: dict, title: str, source: str, numbers: str, under: str = "") -> str:
    return (f'<figure><figcaption>{esc(title)}</figcaption>{f"<p class={chr(34)}under{chr(34)}>{under}</p>" if under else ""}{chart(name, kind, spec | {"label": title})}'
            f'<p class="source">{source}</p><details><summary>Show the numbers</summary>{numbers}</details></figure>')


def short_month(m: int, year: bool = True) -> str:
    return sitedata.MONTHS[m % 100 - 1][:3] + (f" {m // 100}" if year else "")


def short_day(iso: str) -> str:
    """Dec 28, 2026, kept on one line."""
    name, rest = sitedata.day(iso).split(" ", 1)
    return f"{name[:3]} {rest}".replace(" ", "&nbsp;")


def signed_dollars(v: float) -> str:
    """+$18.7 million, or -$40,000 for something under a tenth of a million."""
    return ("+" if v > 0 else "-") + (f"${abs(v) / 1e6:.1f} million" if abs(v) >= 95_000 else f"${round(abs(v), -3):,.0f}")


def place(code: str, city: dict[str, str]) -> str:
    return f"{esc(city.get(code, code))} ({code})"


# ------------------------------------------------------------------------------------------------- blocks
class Blocks:
    """Every table and chart a template can ask for, by name."""

    def __init__(self, r: Results):
        self.r, self.t = r, r.text
        self.v = lambda k: r.entries[k]["value"]
        self.current = sitedata.current()
        self.grades = sitedata.grades()
        self.city = airports.cities()

    def get(self, name: str) -> str:
        return getattr(self, name)()

    # -------------------------------------------------- home and forecasts
    def home_chart(self) -> str:
        d = json.loads(sitedata.BY_MONTH.read_text(encoding="utf-8"))
        months, target = sorted(int(m) for m in d), self.current["month"]
        waiting = target not in months
        axis = [*months, target] if waiting else months
        f = {w: self.v(f"current.{w}.fare") for w in WINDOWS}
        series = [{"name": f"Bought {n} ahead", "color": w, "values": [d[str(m)][w] for m in months] + ([round(f[w], 2)] if waiting else []), "open": [len(axis) - 1] if waiting else None} for w, n in WINDOWS.items()]
        spec = {"labels": [f"{short_month(m, False)} ’{m // 100 % 100}" for m in axis], "full": [sitedata.month_name(m) for m in axis], "series": series, "format": "usd", "low": 0, "height": 360, "side": "Average fare each way"}
        if waiting:
            spec["unknown"] = {"at": len(axis) - 1, "text": f"{sitedata.month_name(target)}: forecast only"}
        rows = [[sitedata.month_name(m), *(fmt_usd(d[str(m)][w]) for w in WINDOWS)] for m in months]
        if waiting:
            rows.append([f"{sitedata.month_name(target)} (forecast)", *(fmt_usd(f[w]) for w in WINDOWS)])
        return figure("home", "lines", spec, "What people paid each way, by how early they bought", f"{TICKETS}. Forecast: this project.", table(["Month", *(f"Bought {n} ahead" for n in WINDOWS.values())], rows),
                      "Average fare on nonstop flights, taxes included, without bag or seat fees. Trips bought 91 days or more ahead are longer on average, which is why that line isn't the lowest.")

    def current_table(self) -> str:
        t = self.t
        rows = [[n, t(f"current.{w}.last_month"), t(f"current.{w}.fare"), t(f"current.{w}.change")] for w, n in WINDOWS.items()]
        rows.append(["All tickets", t("current.all.last_month"), t("current.all.fare"), t("current.all.change")])
        heads = ["Bought before the trip", t("current.last_month_short"), f"{t('current.month_short')} forecast", "Change"]
        return table(heads, rows, new=() if self.current["name"] in self.grades else (2,), label="The current forecast")

    def last_grade(self) -> str:
        """The latest graded forecast by booking window, once there is one."""
        done = [e for e in saved.index() if e["status"] == "main" and e["name"] in self.grades]
        if not done:
            return ""
        e = max(done, key=lambda e: e["month"])
        g, month = self.grades[e["name"]]["first_release"], sitedata.month_name(e["month"])
        parts = [(WINDOWS[w], g["by_window"][k]) for w, k in (("late", "0-21 days"), ("middle", "22-90 days"), ("early", "91+ days"))]
        parts.append(("All tickets", g | {"forecast": g["miss"]["forecast"], "fare_last_month": g["miss"]["fare_last_month"]}))
        rows = [[n, fmt_usd(x["average_forecast"]), fmt_usd(x["average_actual"]), fmt_pct(x["forecast"], 2), fmt_pct(x["fare_last_month"], 2)] for n, x in parts]
        return (f"<h3>The latest grade: {month}</h3>" + table(["Bought before the trip", "Forecast", "What people paid", "Model's average miss", "Last month's fare missed by"], rows, label=f"The grade for {month}")
                + f"<p>Graded on {fmt_int(g['graded'])} fares with at least 50 sampled passengers, weighted by {month}'s passengers. The averages can be close while single routes miss by more, which is what the last two columns count.</p>")

    def past_scores(self) -> str:
        """The test's months and every saved forecast's grade, in one picture."""
        months = list(report.TEST)
        get = lambda m, k: self.r.entries.get(f"clean.test.{m}.{k}", {}).get("value")                          # noqa: E731
        lines = {k: [get(m, k) for m in months] for k in ("regression", "last_month", "moved")}
        rows = [[sitedata.month_name(m), "Test", *(fmt_pct(get(m, k), 2) if get(m, k) is not None else "" for k in ("regression", "last_month", "moved"))] for m in months]
        for e in sorted((e for e in saved.index() if e["status"] == "main"), key=lambda e: e["month"]):
            g = self.grades.get(e["name"])
            miss = g["first_release"]["miss"] if g else {}
            months.append(e["month"])
            for k, n in (("regression", "forecast"), ("last_month", "fare_last_month"), ("moved", "rule_last_month_moved")):
                lines[k].append(miss.get(n))
            rows.append([sitedata.month_name(e["month"]), "Saved before release", *(fmt_pct(miss[n], 2) if n in miss else ("<span class=\"unknown\">not out yet</span>" if n == "forecast" else "") for n in ("forecast", "fare_last_month", "rule_last_month_moved"))])
        spec = {"labels": [f"{short_month(m, False)} ’{m // 100 % 100}" for m in months], "full": [sitedata.month_name(m) for m in months], "format": "pct", "tip": "pct1", "low": 0, "empty": "Not out yet", "side": "Average miss",
                "series": [{"name": "Model", "color": "late", "values": lines["regression"], "dots": True}, {"name": "Last month's fare", "color": "context", "values": lines["last_month"], "dots": True},
                           {"name": "Moved by last year's change", "color": "middle", "values": lines["moved"], "dash": True, "dots": True}],
                "unknown": {"at": len(report.TEST), "text": "Saved forecasts"}}
        return figure("scores", "lines", spec, "Average miss by month, as a share of the real fare", f"{TICKETS}. Forecasts: this project.", table(["Month", "Kind", "Model", "Last month's fare", "Moved by last year's change"], rows, (0, 1)),
                      "Lower is better. January to September 2026 are a test I ran after those months were out, one month at a time. The shaded months are forecasts saved before the release.")

    def saved_table(self) -> str:
        rows = []
        for e in sorted(saved.index(), key=lambda e: (-e["month"], e["status"] != "main")):
            d = json.loads((saved.folder(e["name"]) / "record.json").read_text(encoding="utf-8"))
            g = self.grades.get(e["name"])
            miss = g["first_release"]["miss"] if g else {}
            files = " ".join(f'<a href="downloads/{e["name"]}/{n}">{word}</a>' for n, word in (("forecast.csv", "forecast"), ("record.json", "record"), ("forecast.csv.ots", "proof")) if (saved.folder(e["name"]) / n).exists())
            rows.append([short_month(e["month"]), "Main" if e["status"] == "main" else "Superseded", short_day(d["saved_at"]), fmt_int(d["groups"]),
                         fmt_pct(miss["forecast"], 2) if g else f"due {short_day(d['expected_release'])}", fmt_pct(miss["fare_last_month"], 2) if g else "", fmt_pct(miss["rule_last_month_moved"], 2) if "rule_last_month_moved" in miss else "",
                         fmt_pct(g["first_release"]["ranges_held"], 0) if g else "", files])
        return table(["Month", "Status", "Saved", "Fares", "Model's miss", "Last month's fare", "Moved by last year's change", "Ranges held", "Files"], rows, (0, 1, 2, 8), label="Every saved forecast", stack=(0, 1))

    def airline_scores(self) -> str:
        rows = [[report.NAMES[a], self.t(f"clean.airline.{a}.model"), self.t(f"clean.airline.{a}.last_month")] for a in report.NAMES if f"clean.airline.{a}.model" in self.r.entries]
        return table(["Airline", "Model's miss", "Last month's fare"], sorted(rows, key=lambda x: float(x[1][:-1])), label="Average miss by airline")

    def downloads_current(self) -> str:
        n = self.current["name"]
        return f'<a href="downloads/{n}/forecast.csv">Download the forecast</a>, its <a href="downloads/{n}/record.json">record</a> and its <a href="downloads/{n}/forecast.csv.ots">proof</a>'

    # -------------------------------------------------- price review
    def review_table(self) -> str:
        d = pd.read_csv(report.ROUTES)
        listed, big = d[d.worth_a_look], pd.read_csv(report.BY_DOLLARS)
        key = lambda q: set(zip(q.airline, q.airport_1, q.airport_2))                                         # noqa: E731
        both = pd.concat([listed, big[~pd.Series(list(zip(big.airline, big.airport_1, big.airport_2)), index=big.index).isin(key(listed))]], ignore_index=True)
        top, at = key(big), {k: i for i, k in enumerate(zip(big.airline, big.airport_1, big.airport_2))}
        rows, attrs = [], []
        both["far"] = np.log1p(both.gap).abs().rank(ascending=False, method="first").astype(int)               # the order in percent
        both["big"] = [at.get(k, len(at)) for k in zip(both.airline, both.airport_1, both.airport_2)]
        for x in both.sort_values(["big", "far"]).itertuples():                                              # the page opens on dollars
            k = (x.airline, x.airport_1, x.airport_2)
            rows.append([report.NAMES[x.airline], f'<a href="routes.html#{x.airport_1}-{x.airport_2}">{place(x.airport_1, self.city)} to {place(x.airport_2, self.city)}</a>', fmt_usd(x.fare), fmt_usd(x.normal_fare), fmt_signed(x.gap, 0),
                         "new" if pd.isna(x.gap_year_ago) else fmt_signed(x.gap_year_ago, 0), signed_dollars(x.dollars_from_normal)])
            attrs.append(f'data-a="{x.airline}" data-p="{x.far if x.worth_a_look else ""}" data-d="{at.get(k, "")}"' + ("" if k in at else " hidden"))
        assert len(top) == len(big)
        return table(["Airline", "Route", "Fare", "Normal", "Gap", "Gap a year earlier", "Dollars from normal"], rows, (0, 1), attrs, label="Routes worth a look", stack=(0, 1))

    def airline_options(self) -> str:
        have = pd.read_csv(report.ROUTES).airline.unique()
        return "".join(f'<option value="{a}">{n}</option>' for a, n in sorted(report.NAMES.items(), key=lambda x: x[1]) if a in have)

    # -------------------------------------------------- three routes
    def _case_chart(self, me: str, name: str, title: str, change: dict | None = None) -> str:
        """How far the airline's fares were from normal in each month, by booking window."""
        get = lambda m, w: self.r.entries.get(f"three.{me}.month.{m}.{w}", {})                                 # noqa: E731
        months = sorted({int(k.split(".")[3]) for k in self.r.entries if k.startswith(f"three.{me}.month.")})
        series = [{"name": f"Bought {n} ahead", "color": w, "values": [get(m, w).get("value") for m in months]} for w, n in WINDOWS.items()]
        spec = {"labels": [f"{short_month(m, False)} ’{m // 100 % 100}" for m in months], "full": [sitedata.month_name(m) for m in months], "series": series, "format": "signed0", "height": 320, "side": "Gap from normal"}
        if change:
            spec["change"] = {"at": months.index(change["month"]), "text": change["text"]}
        rows = [[sitedata.month_name(m), *(get(m, w).get("text", "too few") for w in WINDOWS), get(m, "all")["text"]] for m in months]
        return figure(f"{name}-gap", "lines", spec, title, f"{TICKETS}. Normal fares: this project.", table(["Month", *(f"Bought {n} ahead" for n in WINDOWS.values()), "All tickets"], rows, label=title), "Zero is what similar routes cost that month.")

    def _case_windows(self, me: str) -> str:
        t = lambda w, k: self.t(f"three.{me}.{w}.{k}")                                                        # noqa: E731
        rows = [[n, *(t(w, k) for k in ("fare_ago", "fare", "normal_ago", "normal", "gap_ago", "gap"))] for w, n in (*WINDOWS.items(), ("all", "All tickets"))]
        return "<h3>By booking window, July to September</h3>" + table(["Bought before the trip", "Paid, 2025", "Paid, 2026", "Normal, 2025", "Normal, 2026", "Gap, 2025", "Gap, 2026"], rows, label=f"{report.NAMES[me]}'s fares by booking window, July to September", stack=(0,))

    def _case_airlines(self, me: str) -> str:
        start = f"three.{me}.with."
        who = {k.split(".")[3] for k in self.r.entries if k.startswith(start)}
        flew = lambda a: self.r.entries.get(f"{start}{a}.passengers", {}).get("value", 0)                      # noqa: E731
        get = lambda a, k: self.r.entries.get(f"{start}{a}.{k}", {}).get("text", "none")                         # noqa: E731
        keys = ("fare_ago", "fare", "gap_ago", "gap", "passengers_ago", "passengers", "flights_ago", "flights")
        rows = [[report.NAMES[a], *(get(a, k) for k in keys)] for a in sorted(who, key=lambda a: (a != me, -flew(a)))]
        heads = ["Airline", "Paid, 2025", "Paid, 2026", "Gap, 2025", "Gap, 2026", "Nonstop tickets, 2025", "Nonstop tickets, 2026", "Flights, 2025", "Flights, 2026"]
        return "<h3>Every airline on the route, July to September</h3>" + table(heads, rows, label="Every airline on the route, July to September", stack=(0,))

    def delta_chart(self) -> str:
        return self._case_chart("DL", "delta", "Delta's fares next to normal, Atlanta to Detroit", {"month": 202605, "text": "Spirit stops flying"})

    def american_chart(self) -> str:
        return self._case_chart("AA", "american", "American's fares next to normal, New York JFK to Los Angeles", {"month": 202602, "text": "Frontier leaves"})

    def breeze_chart(self) -> str:
        return self._case_chart("MX", "breeze", "Breeze's fares next to normal, Orlando to Raleigh-Durham")

    delta_windows, american_windows, breeze_windows = (lambda self, me=me: self._case_windows(me) for me in ("DL", "AA", "MX"))
    delta_airlines, american_airlines, breeze_airlines = (lambda self, me=me: self._case_airlines(me) for me in ("DL", "AA", "MX"))

    # -------------------------------------------------- rivals
    def rivals_chart(self) -> str:
        parts = (("new_entry", "An airline new to the route started flying it"), ("seasonal_entry", "An airline came back for the season"), ("lasting_exit", "An airline stopped flying it for good"), ("spirit", "Spirit stopped flying it"))
        rows, shown = [], []
        for k, words in parts:
            rows.append({"label": words, "value": None})
            for w, n in WINDOWS.items():
                key = f"rivals.{k}.{w}"
                (low, high), ok = self.v(f"{key}.interval"), self.v(f"{key}.earlier.together")
                rows.append({"label": f"Bought {n} ahead{'' if ok else '*'}", "head": words, "value": self.v(key), "low": low, "high": high, "note": None if ok else "These routes were already moving differently before"})
                shown.append([words, n, self.t(key), self.t(f"{key}.interval"), self.t(f"{key}.routes"), self.t(f"{key}.earlier.together")])
        return figure("rivals", "intervals", {"rows": rows, "format": "signed"}, "Change in the other airlines' fares, compared with similar routes where nothing changed", f"{TICKETS}, and T-100 flight counts.",
                      table(["What happened", "Bought before the trip", "Difference", "95% interval", "Routes", "Moving together before?"], shown, (0, 1)),
                      "Bars are 95% intervals. Blue ones leave out zero, so the change is clear. Gray ones could be chance. On rows with a star, these routes were already moving differently before, so the row doesn't show an effect.")

    def entry_months(self) -> str:
        d = json.loads(report.RIVALS.read_text(encoding="utf-8"))["new_entry"]
        name = lambda k: "Month it started" if k == 0 else f"{abs(k)} month{'s' if abs(k) > 1 else ''} {'before' if k < 0 else 'after'}"             # noqa: E731
        panels = []
        for w in ("late", "middle"):
            x = d[w]
            spec = {"labels": [f"{p['at']:+d}" if p["at"] else "0" for p in x], "full": [name(p["at"]) for p in x], "format": "signed0", "tip": "signed", "low": -0.15, "high": 0.1, "height": 300, "below": "Months from the new airline's first month", "side": "Difference in fare", "legend": False,
                    "series": [{"name": "Difference", "color": w, "values": [p["gap"] for p in x], "low": [p["low"] for p in x], "high": [p["high"] for p in x], "dots": True}],
                    "change": {"at": 6, "text": "New airline starts"}, "label": f"Other airlines' fares around the month a new airline started, bought {WINDOWS[w]} ahead"}
            panels.append(f"<div><h4>Bought {WINDOWS[w]} ahead</h4>{chart(f'entry-{w}', 'lines', spec)}</div>")
        rows = [[name(a["at"]), fmt_signed(a["gap"]), f"{fmt_signed(a['low'])} to {fmt_signed(a['high'])}", fmt_signed(b["gap"]), f"{fmt_signed(b['low'])} to {fmt_signed(b['high'])}", str(a["routes"])] for a, b in zip(d["late"], d["middle"])]
        return (f'<figure><figcaption>Other airlines\' fares, month by month around a new airline\'s start</figcaption><p class="under">Difference from similar routes. The months before should sit near zero. All but one do: four months before, the 22 to 90 day fares were higher. Month 0 is the first month the new airline flew.</p>'
                f'<div class="panels" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,20rem),1fr))">{"".join(panels)}</div><p class="source">{TICKETS}. Pale bars are 95% intervals.</p>'
                f'<details><summary>Show the numbers</summary>{table(["Month", "0 to 21 days", "95% interval", "22 to 90 days", "95% interval", "Routes"], rows)}</details></figure>')

    def spirit_table(self) -> str:
        star = lambda k: "" if self.v(f"{k}.earlier.together") else "*"                                      # noqa: E731
        rows = [[n, self.t(f"rivals.raw.{w}.spirit_routes"), self.t(f"rivals.raw.{w}.other_routes"), self.t(f"rivals.spirit.{w}") + star(f"rivals.spirit.{w}"), self.t(f"rivals.spirit.{w}.interval"), self.t(f"rivals.spirit_route.{w}") + star(f"rivals.spirit_route.{w}"), self.t(f"rivals.spirit_route.{w}.interval")] for w, n in WINDOWS.items()]
        return (table(["Bought before the trip", "Other airlines, Spirit routes", "Other airlines, elsewhere", "Difference, like for like", "95% interval", "Average paid on the route, Spirit counted", "95% interval"], rows, label="Fares after Spirit stopped flying")
                + '<p class="source">* These routes were already moving differently the winter before, so the number doesn\'t show an effect of Spirit leaving. The last two columns are also next to similar routes.</p>')

    # -------------------------------------------------- simulator, planner, methods
    def sim_table(self) -> str:
        words = {"today": "Today's average fares", "fixed": "One fare the whole time", "ladder": "A fare for each window", "seats": "Fares that follow the seats left"}
        case = {"low": "Less sensitive", "middle": "Middle", "high": "More sensitive"}
        rows = [[case[c], words[k], self.t(f"sim.{c}.{k}.revenue"), self.t(f"sim.{c}.{k}.full"), self.t(f"sim.{c}.{k}.sold_out"), self.t(f"sim.{c}.{k}.range")] for c in case for k in words]
        return table(["Buyers", "How the fare is set", "Average revenue", "Seats sold", "Flights that sell out", "Middle 80% of flights"], rows, (0, 1), label="The simulated flight in three cases")

    def demand_table(self) -> str:
        ways = {"fuel": "Fuel, month to month", "rivals": "Rivals' seats", "both": "Both together", "year": "Fuel, against a year earlier (added later)"}
        rows = [[words, n, *(self.t(f"demand.{w}.{k}{x}") for x in ("", ".interval", ".F"))] for k, words in ways.items() for w, n in WINDOWS.items()]
        return table(["What moved the fares", "Bought before the trip", "Estimate", "95% interval", "Strength (needs 10)"], rows, (0, 1), label="The attempts to measure the response to price")

    def planner_table(self) -> str:
        d = json.loads(report.PLANNER.read_text(encoding="utf-8"))["airlines"]
        rows = [[x["name"], fmt_int(x["routes"]), self.t(f"planner.{a}.drop"), self.t(f"planner.{a}.split"), self.t(f"planner.{a}.switch")] for a, x in sorted(d.items(), key=lambda q: q[1]["name"])]
        return table(["Airline", "Routes it has", "Passengers lost", "Routes needed, plain split", "Routes needed, switchback"], rows, label="A $5 test over 12 weeks at each airline")

    def planner_options(self) -> str:
        d = json.loads(report.PLANNER.read_text(encoding="utf-8"))["airlines"]
        return "".join(f'<option value="{a}">{x["name"]}</option>' for a, x in sorted(d.items(), key=lambda q: q[1]["name"]))

    def month_range(self) -> str:
        d = sorted(int(m) for m in json.loads(sitedata.BY_MONTH.read_text(encoding="utf-8")))
        return f"{sitedata.month_name(d[0])} to {sitedata.month_name(d[-1])}"


# -------------------------------------------------------------------------------------------------- pages
def render(name: str, r: Results, blocks: Blocks) -> str:
    raw = (SOURCE / "pages" / f"{name}.html").read_text(encoding="utf-8")
    head, body = raw.split("\n---\n", 1)
    meta = dict(line.split(": ", 1) for line in head.splitlines())
    body = fill(BLOCK.sub(lambda m: blocks.get(m[1]), body), r)
    title = fill(meta["title"], r)
    nav = "".join(f'<a href="{p}.html"{" aria-current=page" if p == name else ""}>{n}</a>' for p, n in PAGES)
    scripts = "".join(f'<script type="module" src="js/{s}"></script>' for s in ("page.js", *meta.get("scripts", "").split()))
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}{'' if name == 'index' else ' | Airfare forecasts'}</title>
<meta name="description" content="{esc(fill(meta['about'], r))}">
<link rel="icon" href="icon.svg" type="image/svg+xml">
<link rel="stylesheet" href="style.css">
</head>
<body>
<a class="skip" href="#main">Skip to the page</a>
<header class="band"><div class="wrap"><a class="name" href="index.html">Airfare forecasts</a><nav aria-label="Pages">{nav}</nav></div></header>
<main class="wrap" id="main">
{body.strip()}
</main>
<footer><div class="wrap">
<p>Fares are what people paid each way, taxes included, without bag or seat fees. They're averages of past tickets, so nothing here is a price you can buy.</p>
<p>Tickets, flights and seats: Bureau of Transportation Statistics. Price indexes: Bureau of Labor Statistics. Fuel: Energy Information Administration.</p>
<p>By Alex Allen. The <a href="{REPO}">code and plan</a> are on GitHub.</p>
</div></footer>
{scripts}
</body>
</html>
"""


ICON = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" fill="#1a3fc4"/><path d="M5 21l8-6 6 4 8-10" fill="none" stroke="#fff" stroke-width="3"/><circle cx="27" cy="9" r="3.5" fill="#ffd23f"/></svg>\n'


# What the pages say in words, as something the numbers have to keep saying.
CLAIMS = (("windows.early_over_middle", lambda v: abs(v) < 0.03, "buying 91 days or more ahead costs about the same as 22 to 90"),
          ("late.G4.gap", lambda v: v < 0, "Allegiant's late buyers pay less"),
          ("windows.G4.early_over_middle", lambda v: v > 0.05, "Allegiant's earliest buyers pay the most"),
          *((f"rivals.entry.{w}.clear", lambda v: not v, "no clear change over every entry together") for w in ("late", "middle")),
          ("rivals.entry.early.clear", bool, "fares for the earliest buyers rose over every entry together"),
          ("rivals.seasonal_entry.early.clear", bool, "fares for the earliest buyers rose when an airline came back for the season"),
          *((f"rivals.seasonal_exit.{w}.clear", bool, "early fares fell when an airline left for the season") for w in ("middle", "early")),
          *((f"rivals.lasting_exit.{w}.clear", lambda v: not v, "no clear change ahead of time when an airline left for good") for w in ("middle", "early")),
          ("rivals.spirit.late_less_early.clear", lambda v: not v, "can't tell whether late buyers were hit harder"),
          ("rivals.spirit_route.middle.earlier.together", bool, "routes Spirit flew moved like the others before, 22 to 90 days ahead"),
          ("clean.months.last_month.interval", lambda v: v[0] > 0, "the lead over last month's fare holds with each month as one observation"),
          ("clean.weights.none", lambda v: v > 0.0701, "with neither weight the model loses to the moved fare"),
          ("sim.middle.fixed_over_today", lambda v: v < 0, "one fare earns less than today's average fares"),
          ("sim.low.fixed_over_today", lambda v: v > 0, "with less sensitive buyers even one fare beats today's"),
          ("clean.decision.last_month.interval", lambda v: v[1] < 0, "the model beat last month's fare in the test"),
          ("clean.decision.moved.interval", lambda v: v[1] < 0, "the model beat the moved fare in the test"),
          ("rivals.new_entry.late.clear", bool, "late fares clearly fell when an airline arrived"),
          ("rivals.new_entry.middle.clear", bool, "fares 22 to 90 days ahead clearly fell when an airline arrived"),
          ("rivals.new_entry.early.clear", lambda v: not v, "no clear change for the earliest buyers"),
          *((f"rivals.spirit.{w}.clear", lambda v: not v, "Spirit's exit did not clearly raise other airlines' fares") for w in ("late", "middle", "early")),
          ("rivals.lasting_exit.late.earlier.together", lambda v: not v, "routes an airline left were already moving apart"),
          ("rivals.seasonal_entry.late.clear", lambda v: not v, "no clear drop when an airline came back for the season"),
          ("rivals.seasonal_entry.middle.clear", lambda v: not v, "no clear drop when an airline came back for the season"),
          ("sim.low.seats_over_ladder", lambda v: abs(v) < 0.002, "following the seats left adds about nothing when buyers are less sensitive"),
          ("three.DL.month.202604.all", lambda v: v < -0.15, "Delta's gap started growing in April"),
          ("three.DL.month.202603.all", lambda v: v > -0.125, "Delta's gap had not grown by March"),
          ("three.DL.late.gap", lambda v: v > -0.2, "Delta's late fares were much closer to normal than its early ones"),
          ("three.DL.early.gap", lambda v: abs(v + 0.486) < 0.005, "Delta's gap was the same 22 to 90 days ahead and 91 days or more ahead"),
          ("three.AA.fare_change", lambda v: abs(v) < 0.02, "American's fare barely moved in a year"),
          *((f"three.AA.{b}.seats", lambda v: v < 106, "American flies about the same planes from JFK to San Francisco and Orange County") for b in ("SFO", "SNA")),
          ("three.DL.with.F9.late_change", lambda v: 0.9 < v < 1.15, "Frontier's late fares doubled in a year"),
          *((f"three.DL.sale.{k}", lambda v: v == 10, "The routes that used the $59 fare most were all from Atlanta, and Frontier flew all of them") for k in ("routes", "from_atlanta", "with_frontier")),
          ("three.DL.sale.without_frontier_most", lambda v: v < 0.01, "The $59 fare was under 1% on the short Atlanta routes Frontier didn't fly"),
          ("three.DL.sale.elsewhere_most", lambda v: v < 0.10, "No route away from Atlanta had the $59 fare on 10% of early tickets"),
          ("three.DL.sale.elsewhere_without", lambda v: 3 <= v <= 12, "The $59 fare turned up on a few routes away from Atlanta without Frontier"),
          ("three.DL.june.flights_change", lambda v: abs(v) < 0.03, "Delta had barely added flights in June"),
          ("three.AA.rest_and_normal", lambda v: abs(v) < 0.04, "Without its most expensive tickets, American's average was close to normal"),
          ("three.MX.with.F9.fare_change", lambda v: abs(v) < 0.05, "Frontier's fare from Orlando to Raleigh-Durham was about the same as a year earlier"),
          ("three.MX.all.gap", lambda v: abs(v) < 0.25, "A gap that size isn't rare at Breeze"),
          ("three.AA.seats_and_gap", lambda v: v < -0.5, "American's gap was smaller in months when its planes had more seats"),
          ("three.MX.with.DL.gap", lambda v: v > 0, "Delta was above normal from Orlando to Raleigh-Durham"),
          ("three.MX.with.WN.gap", lambda v: v > 0, "Southwest was above normal from Orlando to Raleigh-Durham"),
          *((f"three.MX.with.{a}.passengers_change", lambda v: v < 0, "Delta and Southwest both carried fewer people") for a in ("DL", "WN")),
          *((f"three.MX.month.{m}.all", lambda v: -0.225 < v < -0.175, "Breeze's gap has stayed near 21% since June") for m in (202606, 202607, 202608, 202609)),
          ("planner.split_possible", lambda v: v == 0, "no airline has enough routes for the plain split"))


def check_claims(r: Results) -> None:
    wrong = [words for key, holds, words in CLAIMS if not holds(r.entries[key]["value"])]
    if wrong:
        raise ValueError(f"the pages say these and the numbers no longer do: {'; '.join(wrong)}")


def build(out: Path = OUT) -> list[Path]:
    r = Results.load()
    check_claims(r)
    blocks = Blocks(r)
    new = {f"{name}.html": render(name, r, blocks) for name, _ in PAGES}                          # every page has to build before any is replaced
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    for name, text in new.items():
        config.save_text(out / name, text)
    config.save_text(out / "icon.svg", ICON)
    config.save_text(out / ".nojekyll", "")
    shutil.copy(SOURCE / "style.css", out / "style.css")
    shutil.copytree(SOURCE / "js", out / "js")
    (out / "data").mkdir()
    for path in (sitedata.ROUTES, report.SIMULATION, report.PLANNER):
        shutil.copy(path, out / "data" / path.name)
    down = out / "downloads"
    down.mkdir()
    for path in (config.ROOT / "excel" / "Route_Pricing_Workbook.xlsx", report.ROUTES, report.BY_DOLLARS, config.RESULTS_JSON):
        shutil.copy(path, down / path.name)
    for e in saved.index():
        shutil.copytree(saved.folder(e["name"]), down / e["name"])
        if grading.path(e["name"]).exists():
            shutil.copy(grading.path(e["name"]), down / e["name"] / "grade.json")
    return sorted(out.glob("*.html"))
