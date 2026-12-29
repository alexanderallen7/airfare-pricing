# Airfare forecasts

**The site: [alexanderallen7.github.io/airfare-pricing](https://alexanderallen7.github.io/airfare-pricing/)**

Built with Python, SQL, DuckDB, LightGBM, Excel, JavaScript and GitHub Actions.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/fares-dark.svg">
  <img src="docs/fares-light.svg" alt="Average U.S. fare each way by month, for tickets bought 0 to 21, 22 to 90 and 91 or more days ahead" width="880">
</picture>

About 11 weeks after each month ends, the U.S. government publishes 40% of the tickets people flew on that month. I forecast the average fares in that file before it comes out, and save each forecast with proof of its date so it can be graded. The trips have already happened by then, so this says what the file will show. It doesn't say what a ticket will cost next week.

I also use the tickets to look at how airlines price: what late buyers pay, which routes look out of line, and what happens when a rival shows up. There are {{ data.tickets_millions }} of them so far, and I use the {{ tickets.kept_millions }} that are simple nonstop trips.

**The current forecast is for {{ current.month_name }}.** I saved and timestamped it on {{ current.saved_on }}, and it's been public here since {{ current.public_on }}, before the government released that month's tickets. {{ current.when }} It covers {{ current.groups }} fares on {{ current.routes }} routes, and they average {{ current.all.fare }} each way, against {{ current.all.last_month }} in {{ current.last_month_short }}. October 2026 also has an earlier forecast from the same day, which is kept, marked superseded and [explained here](docs/details.md#every-saved-forecast).

## What I found

- **Buying in the last three weeks cost {{ up windows.late_over_middle.least }} to {{ up windows.late_over_middle.most }} more** than buying 22 to 90 days ahead, on the same airline, route and month. The range comes from different ways of weighting the routes. Allegiant runs the other way: its late buyers paid {{ late.G4.less }} less.
- **When an airline started a route it hadn't flown the year before, the others got cheaper.** Their fares fell {{ down rivals.new_entry.late }} for late buyers and {{ down rivals.new_entry.middle }} for people buying 22 to 90 days ahead, next to similar routes. With airlines coming back for the season counted too, there's no clear change in either.
- **After Spirit stopped flying, the other airlines on its routes didn't clearly raise fares more than they did elsewhere.** A rise of several percent can't be ruled out. People on those routes did pay more on average, because Spirit's cheap tickets were gone.
- **Some fares are a long way from what the same airline charges on similar routes.** The biggest gap in dollars is {{ review.dollars.1.airline }} from {{ review.dollars.1.route }}, {{ up review.dollars.1.gap }} above normal. A big gap doesn't mean the price is wrong. I [worked through three of these routes](https://alexanderallen7.github.io/airfare-pricing/three-routes.html), down to what I'd do about each price.
- **In a simulated flight, letting the fare follow the seats left earned {{ up sim.middle.seats_over_today }} more** than today's average fares. How buyers respond to price comes from published studies there, because I tried to measure it from these tickets and couldn't.

## How the forecast did in a test

I forecast January to September 2026 one month at a time, using only what was public before each month's tickets came out. This is how far off each method was on average, so lower is better:

| | All nine months | August and September |
|---|---|---|
| The model | {{ clean.test.all.regression }} | {{ clean.test.second.regression }} |
| Last month's fare | {{ clean.test.all.last_month }} | {{ clean.test.second.last_month }} |
| Last month's fare, moved by what the airline's fares did a year earlier | needs a year of tickets | {{ clean.test.second.moved }} |

**The model beat last month's fare by a little, and that holds up.** Counting each month once, the lead is {{ clean.months.last_month.lead }} (95% interval {{ clean.months.last_month.interval }}).

**The win over the harder rule isn't settled.** It rests on two months, and I'd seen how the simple rules did in both before I wrote the plan. Two of the model's settings only matter once there's a year of tickets, so I set them by judgment. Other settings would have missed by {{ clean.weights.no_route_past }} to {{ clean.weights.all }}, and some of those lose to the rule.

January was the worst month, and in April the model did slightly worse than last month's fare. {{ scores.note }}

## The main limits

- These are fares people paid, taxes included, without bag or seat fees. Nothing here predicts the price of one flight.
- Only nonstop trips on one airline count. The {{ data.connections_share }} of tickets with a connection or a second airline are left out, along with likely award tickets and a few other kinds.
- The file has no cabin, travel day, flight time or seats left, so a fare can look high or low for reasons I can't see.
- The tickets start in July 2025, so the model has seen most months of the year only once.
- The route comparisons show what happened next to similar routes. Something else that changed there at the same time would be counted too.

## Where to look next

- [The details](docs/details.md): every result with its interval, how the forecast works, how the numbers are checked, and the rest of the limits.
- [The queries](sql): six questions answered in SQL, each checked against the published numbers.
- [The workbook](excel/Route_Pricing_Workbook.xlsx): pick an airline and route in Excel, see why its revenue changed, and try new fares.
- [The plan](docs/plan.md): written before any analysis code, with a log of every change since and whether I'd seen a result first.
- [Every number](RESULTS.md) used here, with the function that made it. A test fails if a page doesn't match.

## Run it

You need Python 3.11. The tests run on made-up fares and small samples, with no downloads.

```
python -m venv .venv
.venv/Scripts/python -m pip install -c constraints.txt -e ".[dev]"
.venv/Scripts/python -m pytest
.venv/Scripts/python -m fares check
```

On macOS and Linux it's `.venv/bin/python`. `python -m fares --help` lists every command, in the order they were run.

The tickets come from the [Bureau of Transportation Statistics](https://www.bts.gov/topics/airlines-and-airports/origin-and-destination-survey-data-product). The [details](docs/details.md#credit) list the other sources and the people who studied these tickets first.
