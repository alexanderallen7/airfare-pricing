"""Three routes from the review list, worked through (docs/plan.md, amendment 34).

Every figure is over July to September, this year and last, or for one month. Nothing here is a new model: the
fares are the clean table's, the normal fares are normal.py's, and the flights are the government's T-100 counts.
"""
from __future__ import annotations

import json

import numpy as np
import pandas as pd

from . import config, demand, normal, outside, planner, report, tables
from .results import Results, fmt_int, fmt_pct, fmt_signed, fmt_usd

ROUTES = (("DL", "ATL", "DTW"), ("AA", "JFK", "LAX"), ("MX", "MCO", "RDU"))
NOW, AGO = normal.REVIEW, [m - 100 for m in normal.REVIEW]
SHOWN = 50                                          # tickets behind any average that is shown
COSTLY = 1000.0                                     # dollars each way, for the tickets that pull an average up
SALE = (58, 60)                                     # dollars each way: $59.40 on most routes and $58.40 on some. Found while working on this route
COMMON = 0.10                                       # of a route's early tickets, for that fare to count as a real part of its prices
SUMMER = [202606, 202607, 202608]                   # the months that had most of it
FLIGHTS = 8                                         # how many of a ticket's flights are searched for the route


def fares(d: pd.DataFrame, by: list[str]) -> pd.DataFrame:
    """Average fare, average normal fare and tickets for each group. A group with too few tickets is left out."""
    q = d.assign(paid=d.pax * d.fare, usual=d.pax * d[normal.THE_MODEL], round_trips=d.pax * (1 - d.one_way))
    g = q.groupby(by)[["pax", "paid", "usual", "round_trips"]].sum()
    g = g[g.pax >= SHOWN]
    return pd.DataFrame({"pax": g.pax, "fare": g.paid / g.pax, "normal": g.usual / g.pax, "gap": g.paid / g.usual - 1, "trips": g.pax + g.round_trips})


def flights(flown: pd.DataFrame, sold: pd.DataFrame, a: str, b: str) -> pd.DataFrame:
    """Flights, seats and people aboard by month and airline, both directions. A small jet counts for the airline that sold most of its tickets."""
    here = lambda d: d[(d.a == a) & (d.b == b)]                                                               # noqa: E731
    top = here(sold).sort_values("n", ascending=False).drop_duplicates(["month", "operator"])[["month", "operator", "airline"]]
    f = here(flown).merge(top, on=["month", "operator"], how="left")
    usual = top.groupby(["operator", "airline"]).size().sort_values().reset_index().drop_duplicates("operator", keep="last").set_index("operator").airline
    f["airline"] = f.airline.fillna(f.operator.map(usual)).fillna(f.operator.replace(tables.SAME_AIRLINE))        # the tickets start in July 2025, the flights earlier
    return f.groupby(["month", "airline"])[["flights", "seats", "flown"]].sum()


def _raw(months: list[int]) -> str:
    return "read_parquet([" + ",".join(f"'{tables.on_record()[m].path.as_posix()}'" for m in months) + "])"


def costly(con) -> dict:
    """What the expensive tickets add up to for American from JFK to Los Angeles, and what the ones the government marks would add."""
    con.execute("create or replace temp view legs as " + tables.legs_sql(_raw(NOW), clean=True))
    marked = "why = 'marked in DollarCred'"
    return con.execute(f"""
        select sum(pax) filter (fare >= {COSTLY} and why is null) / sum(pax) filter (why is null) as tickets,
               sum(pax * fare) filter (fare >= {COSTLY} and why is null) / sum(pax * fare) filter (why is null) as money,
               sum(pax * fare) filter (fare < {COSTLY} and why is null) / sum(pax) filter (fare < {COSTLY} and why is null) as rest,
               sum(pax) filter ({marked}) / sum(pax) as marked, sum(pax * fare) filter ({marked}) / sum(pax) filter ({marked}) as marked_fare
        from legs where airline = 'AA' and a = 'JFK' and b = 'LAX' and (why is null or {marked})""").fetchdf().iloc[0].to_dict()


def sale(con, d: pd.DataFrame) -> dict:
    """Where and when Delta sold its $59 fare on tickets bought 22 days or more ahead, which of those routes Frontier flew, and how much of the gap it explains."""
    con.execute("create or replace temp view legs as " + tables.legs_sql(_raw(sorted(tables.on_record())), clean=True))
    at = f"fare >= {SALE[0]} and fare < {SALE[1]}"
    t = con.execute(f"""
        select month, a, b, max(miles) as miles, sum(pax) as n, coalesce(sum(pax) filter ({at}), 0) as cheap, coalesce(sum(pax * fare) filter ({at}), 0) as cheap_paid, sum(pax * fare) as paid
        from legs where why is null and airline = 'DL' and win <> '21AP' group by all""").fetchdf()
    middle = con.execute(f"""
        select month // 100 as year, median(fare) as fare from legs
        where why is null and airline = 'F9' and win <> '21AP' and a = 'ATL' and b = 'DTW' and month in {tuple(NOW + AGO)} group by all""").fetchdf().set_index("year").fare
    here = t[(t.a == "ATL") & (t.b == "DTW")].set_index("month")
    share = lambda months: float(here.cheap[months].sum() / here.n[months].sum())                             # noqa: E731
    routes = t[t.month.isin(SUMMER)].groupby(["a", "b"]).agg(miles=("miles", "max"), n=("n", "sum"), cheap=("cheap", "sum")).reset_index()
    routes = routes[routes.n >= SHOWN]
    rival = set(d[(d.airline == "F9") & d.month.isin(SUMMER)][["a", "b"]].itertuples(index=False, name=None))
    routes["frontier"] = [p in rival for p in zip(routes.a, routes.b)]
    routes["atlanta"], routes["share"] = (routes.a == "ATL") | (routes.b == "ATL"), routes.cheap / routes.n
    has = routes[routes.share >= COMMON]
    short = routes[routes.atlanta & (routes.miles <= has.miles.max()) & (routes.share < COMMON)]
    hobby = routes[(routes.a == "ATL") & (routes.b == "HOU")].iloc[0]                                         # just past the longest of those routes
    return {"hobby": float(hobby.share), "hobby_miles": int(hobby.miles), "share": share(SUMMER), "share_ago": share([202507, 202508]), "september": share([202609]), "routes": len(has), "atlanta": int(has.atlanta.sum()), "frontier": int(has.frontier.sum()), "miles": int(has.miles.max()),
            "without": int((~short.frontier).sum()), "without_most": float(short[~short.frontier].share.max()), "passed": int(short.frontier.sum()), "elsewhere": float(routes[~routes.atlanta].share.max()),
            "elsewhere_without": int(((routes.share >= 0.01) & ~routes.atlanta & ~routes.frontier).sum()), "month": here, "middle": float(middle[2026]), "middle_ago": float(middle[2025])}


def connecting(con) -> float:
    """What people connecting on Delta paid for the Atlanta to Detroit flight, bought 22 days or more ahead, with each ticket split by miles."""
    hit = lambda i: f"coalesce(trim(MktCarrier_{i}) = 'DL' and least(trim(Apt_{i}), trim(Apt_{i + 1})) = 'ATL' and greatest(trim(Apt_{i}), trim(Apt_{i + 1})) = 'DTW', false)::int"   # noqa: E731
    here = range(1, FLIGHTS + 1)
    con.execute(f"""create or replace temp view through as
        select NumPax as pax, TotalAmt as amount, {' + '.join(hit(i) for i in here)} as times,
               {' + '.join(f'{hit(i)} * coalesce(Coupon_SegDist_{i}, 0)' for i in here)} as miles, {' + '.join(f'coalesce(Coupon_SegDist_{i}, 0)' for i in range(1, 24))} as all_miles
        from {_raw(NOW)}
        where not (CouponSeg = 1 or (CouponSeg = 2 and Apt_1 = Apt_3)) and trim(PurWinGrp) in ('2290', '91UP') and DollarCred <> 0
          and TotalAmt / CouponSeg >= {tables.MIN_FARE} and (TotalAmt - coalesce(TaxAmt, 0)) / CouponSeg >= {tables.NEAR_ZERO}""")
    return float(con.execute("select sum(pax * amount * miles / all_miles) / sum(pax * times) from through where times > 0 and all_miles > 0").fetchone()[0])


def work(d: pd.DataFrame, flown: pd.DataFrame, sold: pd.DataFrame, airline: str, a: str, b: str) -> dict:
    """Everything the page says about one route."""
    route = d[(d.a == a) & (d.b == b)]
    route = route.assign(year=route.month.map({m: "now" for m in NOW} | {m: "ago" for m in AGO}))
    mine, f = route[route.airline == airline], flights(flown, sold, a, b)
    quarter = f.reset_index().assign(year=lambda x: x.month.map({m: "now" for m in NOW} | {m: "ago" for m in AGO})).groupby(["airline", "year"])[["flights", "seats", "flown"]].sum()
    return {"month": fares(mine, ["month"]), "month_window": fares(mine, ["month", "win"]), "window": fares(mine, ["year", "win"]), "all": fares(mine, ["year"]),
            "ahead": fares(mine[mine.win != "21AP"], ["year"]), "month_ahead": fares(mine[mine.win != "21AP"], ["month"]), "airlines": fares(route, ["airline", "year"]), "flights": f, "quarter": quarter}


def everything() -> dict:
    """The facts for all three routes, by airline."""
    d = pd.read_parquet(config.TABLES / "normal.parquet")
    flown, sold = outside.t100_by_operator(2024), demand.sold_by()
    out = {airline: work(d, flown, sold, airline, a, b) for airline, a, b in ROUTES}
    places = pd.read_csv(report.ROUTES).set_index(["airline", "airport_1", "airport_2"]).rank_by_dollars
    for airline, a, b in ROUTES:
        out[airline]["place"] = int(places[airline, a, b])
    con = config.connect("4GB")
    out["AA"]["costly"] = costly(con)
    out["DL"]["sale"], out["DL"]["connecting"] = sale(con, tables.load(clean=True)), connecting(con)
    f9 = d[(d.airline == "F9") & (d.a == "ATL") & (d.b == "DTW") & (d.win == "21AP") & d.month.isin(NOW + AGO)]
    out["DL"]["rival_late"] = fares(f9.assign(year=f9.month.map({m: "now" for m in NOW} | {m: "ago" for m in AGO})), ["year"])
    out["AA"]["same_planes"] = {b: work(d, flown, sold, "AA", "JFK", b) for b in ("SFO", "SNA")}
    return out


# ------------------------------------------------------------------------------------------- into the registry
WINDOW = {"21AP": "late", "2290": "middle", "91UP": "early"}
SRC = "cases.register"


def _place(n: int) -> str:
    """2nd, 6th, 596th."""
    return f"{n:,}{'th' if n % 100 in (11, 12, 13) else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"


def _first_month(began: pd.DataFrame, airline: str) -> int:
    """The airline's first month on the route in the flight counts, which go back to January 2024."""
    f = began.reset_index()
    return int(f[(f.airline == airline) & (f.flights >= 10)].month.min())


def register(r: Results, facts: dict) -> None:
    month_name = lambda m: f"{pd.Timestamp(m // 100, m % 100, 1):%B %Y}"                                          # noqa: E731
    note = {"now": "July to September 2026", "ago": "July to September 2025"}
    for (me, a, b) in ROUTES:
        x, k = facts[me], f"three.{me}"

        def one(key: str, row: pd.Series, year: str) -> None:
            tail = "" if year == "now" else "_ago"
            r.add(f"{key}.fare{tail}", float(row.fare), fmt_usd(row.fare), SRC, f"average each way, {note[year]}")
            r.add(f"{key}.normal{tail}", float(row.normal), fmt_usd(row.normal), SRC, f"average normal fare, {note[year]}")
            r.add(f"{key}.gap{tail}", float(row.gap), fmt_signed(row.gap, 0), SRC, note[year])

        for year in ("ago", "now"):
            one(f"{k}.all", x["all"].loc[year], year)
            for w, name in WINDOW.items():
                one(f"{k}.{name}", x["window"].loc[(year, w)], year)
            one(f"{k}.ahead", x["ahead"].loc[year], year)
        now, ago, q = x["all"].loc["now"], x["all"].loc["ago"], x["quarter"]
        for name, v in (("fare", now.fare / ago.fare), ("normal", now.normal / ago.normal), ("passengers", now.pax / ago.pax), ("flights", q.flights[me, "now"] / q.flights[me, "ago"]), ("people", q.flown[me, "now"] / q.flown[me, "ago"])):
            r.add(f"{k}.{name}_change", float(v - 1), fmt_signed(v - 1, 0), SRC, "July to September 2026 over the same months of 2025")
        for m, row in x["month"].iterrows():
            r.add(f"{k}.month.{m}.all", float(row.gap), fmt_signed(row.gap, 0), SRC, "gap from normal in the month")
        for (m, w), row in x["month_window"].iterrows():
            r.add(f"{k}.month.{m}.{WINDOW[w]}", float(row.gap), fmt_signed(row.gap, 0), SRC, "gap from normal in the month")
        r.add(f"{k}.place", x["place"], _place(x["place"]), "normal.review", "its place on the review by dollars from normal")
        r.add(f"{k}.full", float(q.flown[me, "now"] / q.seats[me, "now"]), fmt_pct(q.flown[me, "now"] / q.seats[me, "now"], 0), SRC, "share of its seats filled, July to September 2026")
        r.add(f"{k}.seats", float(q.seats[me, "now"] / q.flights[me, "now"]), fmt_int(q.seats[me, "now"] / q.flights[me, "now"]), SRC, "seats on its average flight, July to September 2026")
        r.add(f"{k}.seats_ago", float(q.seats[me, "ago"] / q.flights[me, "ago"]), fmt_int(q.seats[me, "ago"] / q.flights[me, "ago"]), SRC, "the same in 2025")
        share = now.trips * normal.SAMPLE / q.flown[me, "now"]
        r.add(f"{k}.counted", float(share), fmt_pct(share, 0), SRC, "of the people on its planes, the share on the tickets counted here, with a round trip counted both ways. Estimated from the sample")
        for (other, year), row in x["airlines"].iterrows():
            o, tail = f"{k}.with.{other}", "" if year == "now" else "_ago"
            one(o, row, year)
            r.add(f"{o}.passengers{tail}", float(row.pax * normal.SAMPLE), fmt_int(round(row.pax * normal.SAMPLE, -2)), SRC, f"estimated, {note[year]}. A round trip counts once")
            r.add(f"{o}.flights{tail}", int(q.flights[other, year]), fmt_int(q.flights[other, year]), SRC, f"both directions, {note[year]}")
        for other in sorted({o for o, _ in x["airlines"].index}):
            if (other, "now") in x["airlines"].index and (other, "ago") in x["airlines"].index and other != me:
                v = x["airlines"].pax[other, "now"] / x["airlines"].pax[other, "ago"] - 1
                r.add(f"{k}.with.{other}.passengers_change", float(v), fmt_signed(v, 0), SRC, "July to September 2026 over the same months of 2025")
                v = x["airlines"].fare[other, "now"] / x["airlines"].fare[other, "ago"] - 1
                r.add(f"{k}.with.{other}.fare_change", float(v), fmt_signed(v, 0), SRC, "July to September 2026 over the same months of 2025")
    late = facts["DL"]["rival_late"].fare
    r.add("three.DL.with.F9.late_change", float(late["now"] / late["ago"] - 1), fmt_signed(late["now"] / late["ago"] - 1, 0), SRC, "Frontier's average late fare, July to September 2026 over the same months of 2025")
    f = facts["DL"]["flights"].flights
    for other, m in (("F9", 202602), ("F9", 202603), ("NK", 202504), ("NK", 202604)):
        r.add(f"three.DL.flown.{other}.{m}", int(f[m, other]), fmt_int(f[m, other]), SRC, f"flights that month, both directions, {month_name(m)}")
    dl, s = facts["DL"], facts["DL"]["sale"]
    full = float(dl["flights"].flown[202606, "DL"] / dl["flights"].seats[202606, "DL"])
    r.add("three.DL.june.full", full, fmt_pct(full, 0), SRC, "share of its seats filled in June 2026")
    more = float(f[202606, "DL"] / f[202506, "DL"] - 1)
    r.add("three.DL.june.flights_change", more, fmt_signed(more, 0), SRC, "June 2026 over June 2025")
    ahead = "of its tickets bought 22 days or more ahead, the share at $58 to $60"
    r.add("three.DL.sale.share", s["share"], fmt_pct(s["share"], 0), "cases.sale", f"{ahead}, June to August 2026")
    r.add("three.DL.sale.share_ago", s["share_ago"], fmt_pct(s["share_ago"], 0), "cases.sale", f"{ahead}, July and August 2025")
    r.add("three.DL.sale.september", s["september"], fmt_pct(s["september"], 0), "cases.sale", f"{ahead}, September 2026")
    n, cheap, paid, less = (s["month"][c][SUMMER] for c in ("n", "cheap", "paid", "cheap_paid"))
    usual = dl["month_ahead"].normal[SUMMER]
    for key, v, note in (("gap", paid.sum() / (n * usual).sum() - 1, "gap from normal on tickets bought 22 days or more ahead, June to August 2026"),
                         ("gap_without", (paid - less).sum() / ((n - cheap) * usual).sum() - 1, "the same without the tickets at $58 to $60")):
        r.add(f"three.DL.sale.{key}", float(v), fmt_signed(v, 0), "cases.sale", note)
    r.add("three.DL.sale.routes", s["routes"], fmt_int(s["routes"]), "cases.sale", "Delta routes where 10% or more of those tickets were at $58 to $60, June to August 2026")
    r.add("three.DL.sale.from_atlanta", s["atlanta"], fmt_int(s["atlanta"]), "cases.sale", "of those, the ones from Atlanta")
    r.add("three.DL.sale.with_frontier", s["frontier"], fmt_int(s["frontier"]), "cases.sale", "of those, the ones Frontier sold tickets on in the same months")
    r.add("three.DL.sale.miles", s["miles"], fmt_int(s["miles"]), "cases.sale", "the longest of those routes")
    r.add("three.DL.sale.without_frontier", s["without"], fmt_int(s["without"]), "cases.sale", "Delta's other routes from Atlanta, no longer than those, that Frontier didn't fly")
    r.add("three.DL.sale.without_frontier_most", s["without_most"], fmt_pct(s["without_most"], 1), "cases.sale", "the largest share at $58 to $60 on any of them")
    r.add("three.DL.sale.hobby", s["hobby"], fmt_pct(s["hobby"], 0), "cases.sale", "the share at $58 to $60 from Atlanta to Houston Hobby, which Frontier didn't fly, June to August 2026")
    r.add("three.DL.sale.hobby_miles", s["hobby_miles"], fmt_int(s["hobby_miles"]), "cases.sale", "Atlanta to Houston Hobby, just past the longest of those routes")
    r.add("three.DL.sale.frontier_without_it", s["passed"], fmt_int(s["passed"]), "cases.sale", "Delta's other routes from Atlanta, no longer than those, that Frontier flew and where the fare was under 10% of early tickets")
    r.add("three.DL.sale.elsewhere_most", s["elsewhere"], fmt_pct(s["elsewhere"], 0), "cases.sale", "the largest share at $58 to $60 on any Delta route away from Atlanta")
    r.add("three.DL.sale.elsewhere_without", s["elsewhere_without"], fmt_int(s["elsewhere_without"]), "cases.sale", "routes away from Atlanta, not flown by Frontier, where it was 1% or more")
    comes, drift = json.loads(report.PLANNER.read_text(encoding="utf-8"))["airlines"]["DL"]["noise"]["passengers"]["half"]
    for design in ("split", "switch"):
        v = 1 - float(np.exp(-planner.smallest(design, s["routes"], 12, comes, drift, 0.5)))
        r.add(f"three.DL.test.{design}", v, fmt_pct(v, 0), "planner.smallest", f"the smallest drop in passengers a 12-week {design} test on that many Delta routes would find 80% of the time")
    for tail, v, y in (("", s["middle"], 2026), ("_ago", s["middle_ago"], 2025)):
        r.add(f"three.DL.with.F9.middle_ahead{tail}", v, fmt_usd(v), "cases.sale", f"Frontier's middle ticket bought 22 days or more ahead, July to September {y}")
    r.add("three.DL.connecting", dl["connecting"], fmt_usd(dl["connecting"]), "cases.connecting", "average for this flight on Delta's connecting tickets bought 22 days or more ahead, July to September 2026, splitting each ticket by miles")
    aa = facts["AA"]
    c = aa["costly"]
    r.add("three.AA.rest", float(c["rest"]), fmt_usd(c["rest"]), "cases.costly", "its average without the tickets of $1,000 or more")
    r.add("three.AA.rest_and_normal", float(c["rest"] / aa["all"].normal["now"] - 1), fmt_signed(c["rest"] / aa["all"].normal["now"] - 1, 0), "cases.costly", "that average next to its normal fare, which includes some expensive tickets from other routes")
    r.add("three.AA.marked", float(c["marked"]), fmt_pct(c["marked"], 0), "cases.costly", "share of its tickets here left out because the DollarCred field marks them")
    r.add("three.AA.marked_fare", float(c["marked_fare"]), fmt_usd(c["marked_fare"]), "cases.costly", "their average each way")
    for b, x in aa["same_planes"].items():
        r.add(f"three.AA.{b}.gap", float(x["all"].gap["now"]), fmt_signed(x["all"].gap["now"], 0), SRC, f"American's gap from JFK to {b}, July to September 2026")
        plane = float(x["quarter"].seats["AA", "now"] / x["quarter"].flights["AA", "now"])
        r.add(f"three.AA.{b}.seats", plane, fmt_int(plane), SRC, "seats on its average flight there")
    mx = facts["MX"]["quarter"].flights
    more = float(mx["F9", "now"] / mx["F9", "ago"] - 1)
    r.add("three.MX.with.F9.flights_change", more, fmt_signed(more, 0), SRC, "July to September 2026 over the same months of 2025")
    r.add("three.AA.costly_tickets", float(c["tickets"]), fmt_pct(c["tickets"], 0), "cases.costly", "share of its tickets that cost $1,000 or more each way")
    r.add("three.AA.costly_money", round(float(c["money"]), 9), fmt_pct(c["money"], 0), "cases.costly", "share of what people paid that came from them")
    plane = aa["flights"].xs("AA", level="airline").pipe(lambda d: d.seats / d.flights).reindex(aa["month"].index)
    link = float(aa["month"].gap.corr(plane))
    r.add("three.AA.seats_and_gap", link, f"{link:.2f}", SRC, "correlation over the 15 months between seats on its average flight and its gap from normal")
    began = _first_month(facts["MX"]["flights"], "MX")
    r.add("three.MX.began", began, month_name(began), SRC, "its first month with 10 flights or more on the route. The flight counts used go back to January 2024")
