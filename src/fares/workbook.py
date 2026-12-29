"""excel/Route_Pricing_Workbook.xlsx: one route's fares by booking window, why its revenue changed, and a what-if.

This file writes it, with a live formula for everything that isn't a stored fare. exceltools.py has desktop Excel add the
PivotTable, recalculate, and compare what the formulas give with `route_view` and `what_if` below.
"""
from __future__ import annotations

import re
from pathlib import Path

import numpy as np
import pandas as pd
import xlsxwriter
from xlsxwriter.utility import xl_cell_to_rowcol, xl_rowcol_to_cell

from . import airports, config, normal, simulate
from .results import Results, fmt_int

PATH = config.ROOT / "excel" / "Route_Pricing_Workbook.xlsx"
WINDOWS = {"21AP": "0-21 days", "2290": "22-90 days", "91UP": "91+ days"}
CASES = ("low", "middle", "high")
CASE_NAMES = {"low": "Less sensitive", "middle": "Middle", "high": "More sensitive"}
FONT = {"font_name": "Aptos", "font_size": 11}
INK, QUIET, INPUT, INPUT_FILL, STORED, HEAD, RULE = "#12263A", "#5B6B7A", "#0B5CAD", "#FFF6D6", "#4A5560", "#E8EEF3", "#C6D0D9"
FIRST = ("Delta", "ATL-LGA")
PIVOT_AT = "B6"
BANDS = [(0, 500, "1. Under 500 miles"), (500, 1000, "2. 500 to 999"), (1000, 1500, "3. 1,000 to 1,499"), (1500, 99999, "4. 1,500 or more")]   # numbered, since the buttons sort by name
BUMP = 0.05                                              # the what-if page opens with every fare up 5%


def rows(d: pd.DataFrame, names: dict[str, str]) -> tuple[pd.DataFrame, pd.DataFrame]:
    """The workbook's two data tables: fares by airline, route and window, and one row for each airline and route."""
    v = normal.review(d, normal.THE_MODEL)
    keep = pd.MultiIndex.from_frame(v[["airline", "a", "b"]])

    def quarter(months: list[int]) -> pd.DataFrame:
        q = d[d.month.isin(months)].assign(paid=lambda z: z.pax * z.fare, usual=lambda z: z.pax * z[normal.THE_MODEL])
        return q.groupby(["airline", "a", "b", "win"])[["pax", "paid", "usual"]].sum()

    now, ago = quarter(normal.REVIEW), quarter([m - 100 for m in normal.REVIEW])
    now = now[now.index.droplevel("win").isin(keep)]
    j = now.join(ago[["pax", "paid"]], rsuffix="_ago").reset_index()
    city = airports.cities()
    facts = v.set_index(["airline", "a", "b"])
    at = pd.MultiIndex.from_frame(j[["airline", "a", "b"]])
    band = lambda m: next(n for lo, hi, n in BANDS if lo <= m < hi)                                         # noqa: E731
    marked = facts["rank"].reindex(at).to_numpy() <= normal.LISTED
    n = np.floor(facts.airlines.reindex(at).to_numpy(float)).astype(int)
    fares = pd.DataFrame({"Airline": j.airline.map(names), "Route": j.a + "-" + j.b, "Window": j.win.map(WINDOWS), "Passengers": j.pax * normal.SAMPLE, "Fare": (j.paid / j.pax).round(4),
                          "Normal fare": (j.usual / j.pax).round(4), "Passengers a year ago": j.pax_ago * normal.SAMPLE, "Fare a year ago": (j.paid_ago / j.pax_ago).round(4),
                          "Distance": [band(m) for m in facts.miles.reindex(at)], "Airlines on route": ["4 or more" if x >= 4 else str(x) for x in n], "Worth a look": np.where(marked, "Yes", "No")})
    routes = pd.DataFrame({"Airline": v.airline.map(names), "Route": v.a + "-" + v.b, "From": v.a.map(city), "To": v.b.map(city), "Miles": v.miles.astype(int), "Airlines on route": np.floor(v.airlines).astype(int),
                           "Rank from normal": v["rank"], "Worth a look": np.where(v["rank"] <= normal.LISTED, "Yes", "No")})
    return fares.sort_values(["Airline", "Route", "Window"], ignore_index=True), routes.sort_values(["Airline", "Route"], ignore_index=True)


# ------------------------------------------------------------------------------ the Python copy of the formulas
def route_view(fares: pd.DataFrame, airline: str, route: str) -> dict:
    """What the Route sheet shows for one airline and route."""
    d = fares[(fares.Airline == airline) & (fares.Route == route)].set_index("Window").reindex(list(WINDOWS.values()))
    q1, p1, pn, q0, p0 = (d[c].to_numpy(float) for c in ("Passengers", "Fare", "Normal fare", "Passengers a year ago", "Fare a year ago"))
    both = ~np.isnan(q1) & ~np.isnan(q0) & ~np.isnan(p0)
    out = {"passengers": q1, "fare": p1, "ago": np.where(both, p0, np.nan), "normal": pn, "all": np.nansum(q1 * p1) / np.nansum(q1), "all_normal": np.nansum(q1 * pn) / np.nansum(q1)}
    a, b, c, e = q1[both], p1[both], q0[both], p0[both]
    if both.any():
        r0, r1, base = c @ e, a @ b, (c @ e) / c.sum()
        volume = (a.sum() - c.sum()) * base
        price = a @ (b - e)
        out["split"] = [r0, volume, r1 - r0 - volume - price, price, r1]
    return out


def what_if(fares: pd.DataFrame, airline: str, route: str, change: tuple[float, float, float], sensitivity: dict[str, tuple[float, float]]) -> dict[str, tuple[float, float]]:
    """Passengers and revenue when each window's fare changes, in each case. Demand has a constant elasticity."""
    d = fares[(fares.Airline == airline) & (fares.Route == route)].set_index("Window").reindex(list(WINDOWS.values()))
    q, p, out = d.Passengers.fillna(0).to_numpy(float), d.Fare.fillna(0).to_numpy(float), {}
    for case, (ahead, late) in sensitivity.items():
        e, up = np.array([late, ahead, ahead]), 1 + np.array(change)
        n = q * up ** -e
        out[case] = (float(n.sum()), float(n @ (p * up)))
    return out


def register(r: Results, fares: pd.DataFrame, routes: pd.DataFrame) -> None:
    """The totals the Checks sheet ties to."""
    src = "workbook.rows"
    r.add("workbook.routes", len(routes), fmt_int(len(routes)), src, "airline routes in the workbook")
    r.add("workbook.rows", len(fares), fmt_int(len(fares)), src, "fares by airline, route and window")
    r.add("workbook.marked", int((routes["Worth a look"] == "Yes").sum()), fmt_int((routes["Worth a look"] == "Yes").sum()), src, "routes marked worth a look")
    paid, usual = fares.Passengers * fares.Fare, fares.Passengers * fares["Normal fare"]
    both = fares["Fare a year ago"].notna()
    ago = (fares["Passengers a year ago"] * fares["Fare a year ago"]).where(both, 0)
    price = (fares.Passengers * (fares.Fare - fares["Fare a year ago"])).where(both, 0)
    for key, v, note in (("passengers", fares.Passengers.sum(), "estimated passengers, July to September 2026"), ("revenue", paid.sum(), "what they paid, taxes included"), ("normal", usual.sum(), "what normal fares would have come to"),
                         ("revenue_matched", paid.where(both, 0).sum(), "of that, on routes and windows that also have a fare from a year earlier"), ("revenue_ago", ago.sum(), "a year earlier, on those same routes and windows"), ("price_effect", price.sum(), "of the change in revenue that came from fares")):
        r.add(f"workbook.{key}", round(float(v), 2), fmt_int(v) if key == "passengers" else ("-" if v < 0 else "") + f"${abs(v) / 1e9:.2f} billion", src, note)
    for a, g in fares.groupby("Airline"):
        r.add(f"workbook.{a}.revenue", round(float((g.Passengers * g.Fare).sum()), 2), f"${(g.Passengers * g.Fare).sum() / 1e6:,.0f} million", src, f"{a}, July to September 2026")
        r.add(f"workbook.{a}.passengers", float(g.Passengers.sum()), fmt_int(g.Passengers.sum()), src, f"{a}, July to September 2026")


def register_proof(r: Results, done: dict, proof: dict) -> None:
    r.add("workbook.checks", int(re.search(r"\d+", done["checks"])[0]), re.search(r"\d+", done["checks"])[0], "exceltools.finish", "checks on the Checks sheet, all passing")
    r.add("workbook.compared", proof["numbers"], fmt_int(proof["numbers"]), "exceltools.prove", "numbers the workbook's formulas gave that match Python")
    r.add("workbook.compared_routes", proof["routes"], fmt_int(proof["routes"]), "exceltools.prove", "airline routes picked in Excel to compare them")


# -------------------------------------------------------------------------------------------- the file itself
class Writer:
    """A thin layer over XlsxWriter: cached formats, and formulas stored the way current Excel stores them."""

    def __init__(self, path: Path):
        path.parent.mkdir(parents=True, exist_ok=True)
        self.book = xlsxwriter.Workbook(str(path), {"default_format_properties": FONT, "use_future_functions": True})
        self.formats: dict = {}

    def look(self, **props):
        props = {**FONT, "font_color": "#000000", "valign": "vcenter", **props}
        key = tuple(sorted(props.items()))
        if key not in self.formats:
            self.formats[key] = self.book.add_format(props)
        return self.formats[key]

    def sheet(self, name: str, tab: str, tall: int = 0):
        ws = self.book.add_worksheet(name)
        ws.hide_gridlines(2), ws.set_tab_color(tab), ws.set_default_row(18), ws.set_column("A:A", 2.5)
        ws.set_landscape(), ws.fit_to_pages(1, tall), ws.set_paper(1)
        return ws

    def title(self, ws, words: str, below: str) -> None:
        ws.set_row(1, 30)
        ws.write("B2", words, self.look(font_size=20, bold=True, font_color=INK))
        self.say(ws, "B3", below)

    def say(self, ws, cell: str, words: str, **props) -> None:
        look = self.look(**{"font_color": QUIET, **props})
        (ws.write_formula if words.startswith("=") else ws.write)(cell, words, look)

    def heads(self, ws, cell: str, words: list[str], left: tuple[int, ...] = (0,)) -> None:
        row, col = xl_cell_to_rowcol(cell)
        ws.set_row(row, 33)
        for i, w in enumerate(words):
            ws.write(row, col + i, w, self.look(bold=True, font_color=INK, bg_color=HEAD, bottom=1, bottom_color=RULE, text_wrap=True, valign="bottom", align="left" if i in left else "right"))

    def put(self, ws, cell: str, formula: str, shape: str = "General", **props) -> None:
        look = self.look(num_format=shape, **props)
        if re.search(r"\b(INDEX|XLOOKUP|FILTER)\(", formula):
            ws.write_dynamic_array_formula(f"{cell}:{cell}", formula, look)
        else:
            ws.write_formula(cell, formula, look)

    def enter(self, ws, cell: str, value, shape: str = "General", **props) -> None:
        """A cell for the reader to change."""
        ws.write(cell, value, self.look(font_color=INPUT, bg_color=INPUT_FILL, border=1, border_color=RULE, num_format=shape, **props))


def data_table(w: Writer, ws, name: str, d: pd.DataFrame, shapes: dict[str, str], formulas: dict[str, tuple[str, str]]) -> None:
    heads = [*d.columns, *formulas]
    look = lambda h: w.look(bold=True, font_color=INK, bg_color=HEAD, text_wrap=True, valign="bottom")         # noqa: E731
    columns = [{"header": h, "header_format": look(h)} | ({"formula": formulas[h][0], "format": w.look(num_format=formulas[h][1])} if h in formulas else {}) for h in heads]
    ws.add_table(3, 0, 3 + len(d), len(heads) - 1, {"name": name, "columns": columns, "style": None, "autofilter": True})
    ws.set_row(3, 33)
    for j, h in enumerate(d.columns):
        f = w.look(font_color=STORED, num_format=shapes.get(h, "General"))
        for i, v in enumerate(d[h].tolist()):
            if not (isinstance(v, float) and v != v):
                ws.write(4 + i, j, v, f)
    ws.freeze_panes(4, 2)


USD, USD0, INT, PCT, SIGNED = "$#,##0.00", "$#,##0;-$#,##0", "#,##0", "0.0%", "+0.0%;-0.0%;0.0%"


def write(path: Path, fares: pd.DataFrame, routes: pd.DataFrame, r: Results) -> None:
    w = Writer(path)
    s = {n: w.sheet(n, c, int(n in ("Start", "Route", "What if", "Airlines"))) for n, c in (("Start", INK), ("Route", "#D9822B"), ("What if", "#D9822B"), ("Airlines", "#2F7F79"), ("Checks", "#2F7F79"), ("Fares", RULE), ("Routes", RULE), ("Results", RULE))}
    end = 4 + len(routes)
    name = w.book.define_name
    name("Airline", "=Route!$C$5"), name("Route_", "=Route!$C$6"), name("Flown", "=Route!$H$5")
    name("First_route", f"=MATCH(Airline,Routes!$A$5:$A${end},0)")
    name("Route_list", f"=INDEX(Routes!$B$5:$B${end},First_route):INDEX(Routes!$B$5:$B${end},First_route+COUNTIF(Routes!$A$5:$A${end},Airline)-1)")
    names = sorted(routes.Airline.unique())
    name("Airline_list", f"=Checks!$H$6:$H${5 + len(names)}")

    # ------------------------------------------------------------------ stored data
    ws = s["Fares"]
    ws.write("A1", "Fares by airline, route and booking window", w.look(font_size=16, bold=True, font_color=INK))
    ws.write("A2", "July to September 2026, and the same months of 2025. Gray columns come from the ticket files. Black ones are formulas.", w.look(font_color=QUIET))
    data_table(w, ws, "Fares", fares, {"Passengers": INT, "Fare": USD, "Normal fare": USD, "Passengers a year ago": INT, "Fare a year ago": USD},
               {"Revenue": ("=[@Passengers]*[@Fare]", USD0), "Revenue at normal fares": ("=[@Passengers]*[@[Normal fare]]", USD0),
                "Revenue a year ago": ('=IF([@[Fare a year ago]]="",0,[@[Passengers a year ago]]*[@[Fare a year ago]])', USD0),
                "From fares": ('=IF([@[Fare a year ago]]="",0,[@Passengers]*([@Fare]-[@[Fare a year ago]]))', USD0),
                "From passengers": ('=IF([@[Fare a year ago]]="",0,([@Passengers]-[@[Passengers a year ago]])*[@[Fare a year ago]])', USD0),
                "Key": ('=[@Airline]&"|"&[@Route]&"|"&[@Window]', "General")})
    ws.set_column("A:B", 13), ws.set_column("C:P", 13.5), ws.set_column("Q:Q", 30)
    ws = s["Routes"]
    ws.write("A1", "Routes", w.look(font_size=16, bold=True, font_color=INK))
    ws.write("A2", "One row for each airline and route. City names are the Bureau of Transportation Statistics' own.", w.look(font_color=QUIET))
    data_table(w, ws, "Routes", routes, {"Miles": INT}, {})
    ws.set_column("A:B", 13), ws.set_column("C:D", 32), ws.set_column("E:H", 13)

    # ------------------------------------------------------------------ one route
    ws = s["Route"]
    w.title(ws, "One route", "Pick an airline, then one of its routes. Everything on this page and the next follows.")
    for cell, words in (("B5", "Airline"), ("B6", "Route")):
        ws.write(cell, words, w.look(bold=True))
    w.enter(ws, "C5", FIRST[0], bold=True), w.enter(ws, "C6", FIRST[1], bold=True)
    ws.data_validation("C5", {"validate": "list", "source": "=Airline_list"})
    ws.data_validation("C6", {"validate": "list", "source": "=Route_list", "error_type": "warning", "error_title": "Not on the list", "error_message": "This airline has no such route in the data."})
    ws.write_formula("H5", "=COUNTIFS(Routes[Airline],Airline,Routes[Route],Route_)>0", w.look(font_color="#FFFFFF"))
    pick = lambda c: f'INDEX(Routes[{c}],MATCH(1,INDEX((Routes[Airline]=Airline)*(Routes[Route]=Route_),0),0))'      # noqa: E731
    w.put(ws, "D5", f'=IF(Flown,{pick("From")}&" to "&{pick("To")},Airline&" has no such route here. Pick one from the list in C6.")', bold=True, font_color=INK)
    w.put(ws, "D6", f'=IF(Flown,TEXT({pick("Miles")},"#,##0")&" miles, "&{pick("Airlines on route")}&IF({pick("Airlines on route")}=1," airline"," airlines")&" on the route"&IF({pick("Worth a look")}="Yes",". On the list of routes worth a look.","."),"")', font_color=QUIET)
    ws.write("B8", "What people paid each way, July to September 2026", w.look(bold=True, font_size=13, font_color=INK))
    w.heads(ws, "B9", ["Bought before the trip", "Passengers", "Share", "Fare", "A year ago", "Change", "Normal fare", "Against normal"])
    for i, window in enumerate(WINDOWS.values(), 10):
        ws.write(f"B{i}", window, w.look())
        x = lambda c: f'XLOOKUP(Airline&"|"&Route_&"|"&$B{i},Fares[Key],Fares[{c}],"")'                      # noqa: B023, E731
        w.put(ws, f"C{i}", f'={x("Passengers")}', INT)
        w.put(ws, f"D{i}", f'=IF(C{i}="","",C{i}/C$13)', PCT)
        w.put(ws, f"E{i}", f'={x("Fare")}', USD)
        w.put(ws, f"F{i}", f'=IF({x("Fare a year ago")}=0,"",{x("Fare a year ago")})', USD)
        w.put(ws, f"G{i}", f'=IF(OR(E{i}="",F{i}=""),"",E{i}/F{i}-1)', SIGNED)
        w.put(ws, f"H{i}", f'={x("Normal fare")}', USD)
        w.put(ws, f"I{i}", f'=IF(E{i}="","",E{i}/H{i}-1)', SIGNED)
    line = {"bold": True, "top": 1, "top_color": RULE}
    of = lambda c: f"SUMIFS(Fares[{c}],Fares[Airline],Airline,Fares[Route],Route_)"                             # noqa: E731
    ws.write("B13", "All tickets", w.look(**line))
    w.put(ws, "C13", f'=IF(Flown,{of("Passengers")},"")', INT, **line), w.put(ws, "D13", '=IF(Flown,SUM(D10:D12),"")', PCT, **line), w.put(ws, "E13", f'=IF(Flown,{of("Revenue")}/C13,"")', USD, **line)
    for c in "FG":
        ws.write(f"{c}13", "", w.look(**line))
    w.put(ws, "H13", f'=IF(Flown,{of("Revenue at normal fares")}/C13,"")', USD, **line), w.put(ws, "I13", '=IF(Flown,E13/H13-1,"")', SIGNED, **line)
    w.say(ws, "B14", "Passengers are estimates: the file holds 40% of tickets, so each counts as 2.5. A blank means fewer than 50 tickets in a month, or no flights a year ago.")
    ws.write("B16", "Why revenue changed from a year ago, taxes included", w.look(bold=True, font_size=13, font_color=INK))
    w.heads(ws, "B17", ["", "Dollars", "Share of last year"])
    n0, r0, n1, r1, pr = (f"SUMIFS(Fares[{c}],Fares[Airline],Airline,Fares[Route],Route_,Fares[Fare a year ago],\">0\")" for c in ("Passengers a year ago", "Revenue a year ago", "Passengers", "Revenue", "From fares"))
    steps = [("Revenue a year ago", f'=IF(Flown,{r0},"")'), ("More or fewer passengers (volume)", f'=IF(N(C18)=0,"",({n1}-{n0})*C18/{n0})'), ("When they bought (mix)", '=IF(N(C18)=0,"",C22-C18-C19-C21)'),
             ("Higher or lower fares (price)", f'=IF(N(C18)=0,"",{pr})'), ("Revenue now", f'=IF(N(C18)=0,"",{r1})')]
    for i, (words, f) in enumerate(steps, 18):
        style = {"bold": True} if i in (18, 22) else {}
        ws.write(f"B{i}", words, w.look(**style)), w.put(ws, f"C{i}", f, USD0, **style), w.put(ws, f"D{i}", f'=IF(N($C$18)=0,"",C{i}/$C$18)', PCT if i in (18, 22) else SIGNED, **style)
    ws.merge_range("B23:D24", "Only windows with enough tickets in both years are counted here, so this can be less than all the revenue above.", w.look(font_color=QUIET, text_wrap=True, valign="top"))
    ws.set_column("B:B", 34), ws.set_column("C:I", 14.5)
    chart = w.book.add_chart({"type": "column"})
    for col, words, color in (("F", "A year ago", "#B9C6D1"), ("E", "Now", "#D9822B"), ("H", "Normal", "#2F7F79")):
        chart.add_series({"name": words, "categories": "=Route!$B$10:$B$12", "values": f"=Route!${col}$10:${col}$12", "fill": {"color": color}, "gap": 70, "overlap": -5})
    chart.set_title({"name": "Fare each way, by when the ticket was bought", "name_font": {"size": 12, "color": INK, "bold": True}, "overlay": False, "layout": {"x": 0.02, "y": 0.03}})
    chart.set_y_axis({"num_format": "$#,##0", "major_gridlines": {"visible": True, "line": {"color": "#E3E8EC"}}, "line": {"none": True}, "min": 0}), chart.set_x_axis({"line": {"color": RULE}})
    chart.set_legend({"position": "bottom"}), chart.set_size({"width": 560, "height": 300}), chart.set_chartarea({"border": {"color": RULE}})
    ws.insert_chart("E16", chart, {"x_offset": 20, "y_offset": 0, "description": "Column chart of the route's fare a year ago, now and normal, in each booking window"})

    # ------------------------------------------------------------------ what if
    ws = s["What if"]
    w.title(ws, "What if fares changed?", '=IF(Flown,Airline&", "&Route_&". Change the yellow cells. Passengers respond as the elasticities say.","Pick a route on the Route page first.")')
    w.heads(ws, "B5", ["Bought before the trip", "Fare now", "Change it by", "New fare", "Passengers now", "Revenue now"])
    for i, k in ((6, 10), (7, 11), (8, 12)):
        ws.write_formula(f"B{i}", f"=Route!B{k}", w.look()), w.put(ws, f"C{i}", f"=Route!E{k}", USD), w.enter(ws, f"D{i}", BUMP, SIGNED)
        w.put(ws, f"E{i}", f'=IF(C{i}="","",C{i}*(1+D{i}))', USD), w.put(ws, f"F{i}", f"=Route!C{k}", INT), w.put(ws, f"G{i}", f'=IF(C{i}="","",C{i}*F{i})', USD0)
    ws.write("B9", "All tickets", w.look(**line))
    for c in "CDE":
        ws.write(f"{c}9", "", w.look(**line))
    w.put(ws, "F9", "=SUM(F6:F8)", INT, **line), w.put(ws, "G9", "=SUM(G6:G8)", USD0, **line)
    ws.data_validation("D6:D8", {"validate": "decimal", "criteria": "between", "minimum": -0.5, "maximum": 1, "error_title": "Out of range", "error_message": "Enter a change from -50% to 100%."})
    w.heads(ws, "B11", ["How much passengers respond", *CASE_NAMES.values()])
    for i, (words, j) in enumerate((("Late buyers, 0-21 days", 1), ("Everyone earlier", 0)), 12):
        ws.write(f"B{i}", words, w.look())
        for c, case in zip("CDE", CASES):
            w.enter(ws, f"{c}{i}", -simulate.CASES[case][j], "0.00")
    ws.data_validation("C12:E13", {"validate": "decimal", "criteria": "between", "minimum": -10, "maximum": 0, "error_title": "Out of range", "error_message": "Enter a number from -10 to 0."})
    w.say(ws, "B14", "Percent change in passengers for a 1% higher fare. From published studies: these tickets could not pin it down.")
    w.heads(ws, "B16", ["If fares change", *CASE_NAMES.values()])
    ws.write("B17", "Passengers", w.look()), ws.write("B18", "Change in passengers", w.look()), ws.write("B19", "Revenue", w.look(bold=True)), ws.write("B20", "Change in revenue", w.look(bold=True)), ws.write("B21", "Change in revenue, dollars", w.look(bold=True))
    for c in "CDE":
        at = lambda k: f"{c}$12" if k == 6 else f"{c}$13"                                                   # noqa: B023, E731
        w.put(ws, f"{c}17", "=" + "+".join(f"N($F${k})*(1+$D${k})^{at(k)}" for k in (6, 7, 8)), INT)
        w.put(ws, f"{c}18", f'=IF($F$9=0,"",{c}17/$F$9-1)', SIGNED)
        w.put(ws, f"{c}19", "=" + "+".join(f"N($G${k})*(1+$D${k})^(1+{at(k)})" for k in (6, 7, 8)), USD0, bold=True)
        w.put(ws, f"{c}20", f'=IF($G$9=0,"",{c}19/$G$9-1)', SIGNED, bold=True), w.put(ws, f"{c}21", f'=IF($G$9=0,"",{c}19-$G$9)', "+$#,##0;-$#,##0;$0", bold=True)
    w.say(ws, "B22", "Three months of nonstop tickets, taxes included. It leaves out seats, costs and full planes. The studies are of whole markets: if rivals don't match a higher fare, more people would leave than this says.")
    ws.set_column("B:B", 34), ws.set_column("C:G", 15)
    chart = w.book.add_chart({"type": "bar"})
    chart.add_series({"name": "Change in revenue", "categories": "='What if'!$C$16:$E$16", "values": "='What if'!$C$20:$E$20", "fill": {"color": "#D9822B"}, "gap": 60, "data_labels": {"value": True, "num_format": SIGNED}})
    chart.set_title({"name": "Change in revenue", "name_font": {"size": 12, "color": INK, "bold": True}}), chart.set_legend({"none": True}), chart.set_size({"width": 640, "height": 230})
    chart.set_x_axis({"num_format": "0%", "major_gridlines": {"visible": True, "line": {"color": "#E3E8EC"}}}), chart.set_y_axis({"label_position": "low", "reverse": True}), chart.set_chartarea({"border": {"color": RULE}})
    ws.insert_chart("B24", chart, {"description": "Bar chart of the change in revenue in the three cases of price sensitivity"})

    # ------------------------------------------------------------------ the PivotTable goes here
    ws = s["Airlines"]
    w.title(ws, "Airlines side by side", "A PivotTable over the Fares sheet, July to September 2026. Use the buttons to pick booking windows, distances and routes worth a look.")
    w.say(ws, "B4", "Fares are averages over passengers, taxes included, without bag or seat fees.")
    ws.set_column("B:B", 16), ws.set_column("C:G", 15)

    # ------------------------------------------------------------------ checks
    ws = s["Checks"]
    w.title(ws, "Checks", '=IF(COUNTIF(F6:F200,"Fail")=0,"Pass: all "&COUNTIF(F6:F200,"Pass")&" checks agree.","Fail: "&COUNTIF(F6:F200,"Fail")&" of the checks below do not agree.")')
    w.heads(ws, "B5", ["What is checked", "In this workbook", "It should be", "Difference", "Result"])
    ws.write("H5", "Airlines", w.look(bold=True, font_color=INK, bg_color=HEAD))
    for i, a in enumerate(names):
        ws.write(5 + i, 7, a, w.look(font_color=STORED))
    keys = sorted(k for k in r.entries if k.startswith("workbook.") and "compared" not in k and k != "workbook.checks" and isinstance(r.entries[k]["value"], (int, float))) + ["review.compared"]
    res = lambda k: f'XLOOKUP("{k}",Results[Name],Results[Value])'                                             # noqa: E731
    checks = [("Fares: rows", "ROWS(Fares[Fare])", res("workbook.rows"), 0), ("Routes: rows", "ROWS(Routes[Route])", res("workbook.routes"), 0), ("Routes, against the published list", "ROWS(Routes[Route])", res("review.compared"), 0),
              ("Routes worth a look", 'COUNTIFS(Routes[Worth a look],"Yes")', res("workbook.marked"), 0), ("Passengers", "SUM(Fares[Passengers])", res("workbook.passengers"), 0.5),
              ("Revenue, taxes included", "SUM(Fares[Revenue])", res("workbook.revenue"), 100), ("Revenue at normal fares", "SUM(Fares[Revenue at normal fares])", res("workbook.normal"), 100),
              ("Revenue where both years have a fare", 'SUMIFS(Fares[Revenue],Fares[Fare a year ago],">0")', res("workbook.revenue_matched"), 100),
              ("Revenue a year ago, in the same places", "SUM(Fares[Revenue a year ago])", res("workbook.revenue_ago"), 100), ("Change that came from fares", "SUM(Fares[From fares])", res("workbook.price_effect"), 100)]
    for a in names:
        checks += [(f"{a}: revenue", f'SUMIFS(Fares[Revenue],Fares[Airline],"{a}")', res(f"workbook.{a}.revenue"), 100), (f"{a}: passengers", f'SUMIFS(Fares[Passengers],Fares[Airline],"{a}")', res(f"workbook.{a}.passengers"), 0.5)]
    checks += [("PivotTable: passengers, no button pressed", f'IFERROR(GETPIVOTDATA("Passengers ",Airlines!${PIVOT_AT[0]}${PIVOT_AT[1:]}),0)', "SUM(Fares[Passengers])", 0.5), ("PivotTable: revenue, no button pressed", f'IFERROR(GETPIVOTDATA("Revenue ",Airlines!${PIVOT_AT[0]}${PIVOT_AT[1:]}),0)', "SUM(Fares[Revenue])", 1),
               ("This route: volume, mix and price add up", "N(Route!C18)+N(Route!C19)+N(Route!C20)+N(Route!C21)", "N(Route!C22)", 0.01), ("This route: shares add to 100%", "N(Route!D13)", "1*Flown", 1e-9),
               ("This route: passengers on the two pages", "'What if'!F9", "N(Route!C13)", 0.01), ("This route: revenue on the two pages", "'What if'!G9", "N(Route!C13)*N(Route!E13)", 0.01)]
    for i, (words, a, b, near) in enumerate(checks, 6):
        ws.write(f"B{i}", words, w.look()), w.put(ws, f"C{i}", f"={a}", "#,##0.00"), w.put(ws, f"D{i}", f"={b}", "#,##0.00"), w.put(ws, f"E{i}", f"=ROUND(C{i}-D{i},6)", "#,##0.00;-#,##0.00;0.00"), w.put(ws, f"F{i}", f'=IF(ABS(E{i})<={near},"Pass","Fail")', align="right")
    last = 5 + len(checks)
    ws.conditional_format(f"F6:F{last}", {"type": "cell", "criteria": "==", "value": '"Fail"', "format": w.book.add_format({"bg_color": "#F8D7CF", "font_color": "#8C2F14", "bold": True})})
    ws.conditional_format(f"F6:F{last}", {"type": "cell", "criteria": "==", "value": '"Pass"', "format": w.book.add_format({"font_color": "#1E6B52"})})
    w.say(ws, f"B{last + 2}", "The totals it should match are on the Results sheet, copied from RESULTS.md. Fares are stored to a hundredth of a cent, so dollar totals can be off by a few dollars in billions.")
    ws.set_column("B:B", 42), ws.set_column("C:F", 19), ws.set_column("H:H", 14)

    ws = s["Results"]
    ws.write("A1", "Results", w.look(font_size=16, bold=True, font_color=INK)), ws.write("A2", "Copied from the project's RESULTS.md, which the code writes.", w.look(font_color=QUIET))
    data_table(w, ws, "Results", pd.DataFrame({"Name": keys, "Value": [float(r.entries[k]["value"]) for k in keys], "What it is": [r.entries[k]["note"] for k in keys]}), {"Value": "#,##0.00"}, {})
    ws.set_column("A:A", 34), ws.set_column("B:B", 22), ws.set_column("C:C", 60)

    # ------------------------------------------------------------------ start
    ws = s["Start"]
    w.title(ws, "Route pricing workbook", "What people paid on U.S. nonstop flights in July to September 2026, by airline, route and how early they bought.")
    ws.write("B5", "Where to go", w.look(bold=True, font_size=13, font_color=INK))
    for i, (sheet, words) in enumerate((("Route", "Pick an airline and a route. See its fares by booking window, against last year and against normal, and why revenue changed."), ("What if", "Change the fare in each booking window and see passengers and revenue in three cases."),
                                        ("Airlines", "Compare airlines in a PivotTable, with buttons to filter it."), ("Checks", "Every total in the workbook, tied to the project's published results.")), 6):
        ws.write_url(f"B{i}", f"internal:'{sheet}'!A1", w.look(font_color=INPUT, underline=1), sheet), ws.write(f"C{i}", words, w.look())
    ws.write("B11", "Colors", w.look(bold=True, font_size=13, font_color=INK))
    w.enter(ws, "B12", "Yellow, blue text"), ws.write("C12", "A cell for you to change", w.look()), ws.write("B13", "Black", w.look()), ws.write("C13", "A formula", w.look()), ws.write("B14", "Gray", w.look(font_color=STORED)), ws.write("C14", "Stored data, on the Fares, Routes and Results sheets", w.look())
    ws.write("B16", "Read this first", w.look(bold=True, font_size=13, font_color=INK))
    notes = ["Fares are what people paid each way, taxes included, without bag or seat fees. That matters most for Allegiant, Frontier and Breeze.",
             "Only nonstop trips on one airline count: one-way tickets, and half of each round trip. Connecting passengers are left out, so passengers and revenue are lower than a route's totals. Averages need at least 50 sampled tickets in a month.",
             "A normal fare is what similar routes cost, from a model that never saw the route. A fare far from it is worth a look, and can have a good reason.",
             "The file shows the month a ticket was used, and not the day, the cabin or how full the plane was.",
             "Source: Bureau of Transportation Statistics, Origin and Destination Survey (DB1C). The checks sheet says: "]
    for i, words in enumerate(notes, 17):
        ws.write(f"B{i}", words, w.look())
    ws.write_formula("B22", "=Checks!B3", w.look(bold=True, font_color=INK))
    ws.set_column("B:B", 22), ws.set_column("C:C", 100)
    s["Start"].activate()
    w.book.set_properties({"title": "Route pricing workbook", "author": "Alex Allen", "comments": "Fares by airline, route and booking window, July to September 2026"})
    w.book.set_calc_mode("auto")
    w.book.close()
