# Airfare forecasts

About ten weeks after each month ends, the U.S. government publishes 40% of the tickets people flew on that month. I forecast the average fares in that file before it comes out, and save the forecast with its date so anyone can grade it.

**The first forecast is for October 2026.** I saved it on December 28, 2026, and the government should publish October's tickets around January 15, 2027. It has {{ forecast.202610.groups }} fares on {{ forecast.202610.routes }} routes, each for one airline, one route and one booking window. I expect them to average {{ forecast.202610.all.fare }} each way, up from {{ forecast.202610.all.last_month }} in September ({{ forecast.202610.all.change }}).

| Bought | September | October forecast | Change |
|---|---|---|---|
| 0 to 21 days before the trip | {{ forecast.202610.late.last_month }} | {{ forecast.202610.late.fare }} | {{ forecast.202610.late.change }} |
| 22 to 90 days | {{ forecast.202610.middle.last_month }} | {{ forecast.202610.middle.fare }} | {{ forecast.202610.middle.change }} |
| 91 days or more | {{ forecast.202610.early.last_month }} | {{ forecast.202610.early.fare }} | {{ forecast.202610.early.change }} |

Averages use September's passengers. The [forecast](forecasts/2026-10/forecast.csv) has a range for each fare, and its [record](forecasts/2026-10/record.json) lists the files it was made from. The forecast's SHA-256 is `{{ forecast.202610.sha256 }}`.

## How well it did in the test

**The model beat both simple rules, by a small amount.** I forecast January to September 2026 one month at a time. Each forecast used only the tickets from earlier months and price indexes that come out before that month's tickets do. The model missed by {{ test.all.regression }} on average. Guessing last month's fare missed by {{ test.all.last_month }}. In dollars that's {{ scores.regression.dollars }} a ticket against {{ scores.last_month.dollars }}.

The harder rule takes last month's fare and moves it by what the airline's fares did at the same time a year earlier. The data starts in July 2025, so that rule only works for August and September. There it missed by {{ test.second.moved }}, and the model missed by {{ test.second.regression }}.

| 2026 | Last month's fare | Moved by last year's change | Model | Fares graded |
|---|---|---|---|---|
| January | {{ test.202601.last_month }} |  | {{ test.202601.regression }} | {{ test.202601.groups }} |
| February | {{ test.202602.last_month }} |  | {{ test.202602.regression }} | {{ test.202602.groups }} |
| March | {{ test.202603.last_month }} |  | {{ test.202603.regression }} | {{ test.202603.groups }} |
| April | {{ test.202604.last_month }} |  | {{ test.202604.regression }} | {{ test.202604.groups }} |
| May | {{ test.202605.last_month }} |  | {{ test.202605.regression }} | {{ test.202605.groups }} |
| June | {{ test.202606.last_month }} |  | {{ test.202606.regression }} | {{ test.202606.groups }} |
| July | {{ test.202607.last_month }} |  | {{ test.202607.regression }} | {{ test.202607.groups }} |
| August | {{ test.202608.last_month }} | {{ test.202608.moved }} | {{ test.202608.regression }} | {{ test.202608.groups }} |
| September | {{ test.202609.last_month }} | {{ test.202609.moved }} | {{ test.202609.regression }} | {{ test.202609.groups }} |
| All nine | {{ test.all.last_month }} | | **{{ test.all.regression }}** | {{ test.all.groups }} |

These are average misses in percent, weighted by passengers. The model's lead is {{ decision.last_month.gap }} over last month's fare (95% interval {{ decision.last_month.interval }}) and {{ decision.moved.gap }} over the moved fare ({{ decision.moved.interval }}). A perfect forecast would still miss by about {{ scores.unavoidable }}, because each published fare is an average over a sample.

- **January was the worst month.** Fares dropped after the holidays, there was no earlier January to learn from, and the model called fares too high ({{ test.202601.signed }} on average). It did worse than last month's fare in April.
- **The ranges are uneven.** They're meant to hold the real fare 80% of the time. They held {{ ranges.held }} overall, and {{ ranges.202601 }} in January.
- **Some airlines are harder.** The average miss was {{ airline.AA.model }} at American and {{ airline.G4.model }} at Allegiant.
- **Two of the nine months weren't a surprise.** I had seen how the simple rules did in August and September before I wrote the plan. October is the first clean test.

## What should a seat cost?

**I also work out a normal fare for each route, from what similar routes cost.** A model predicts it from distance, month, the airlines on the route, seats, airport size and how much of the traffic is vacation travel. It never sees the route it's predicting. On {{ normal.routes }} airport pairs it missed by {{ normal.trees }} on average, against {{ normal.curve }} for a plain curve of fare against distance.

The [full table](results/routes_against_normal.csv) compares {{ review.compared }} airline routes with their normal fares for July to September 2026, and marks the 25 furthest off at each airline as worth a look. This is the furthest one at each:

| Airline | Route | Fare | Normal | Gap | Gap a year earlier |
|---|---|---|---|---|---|
| Alaska | {{ review.AS.first.route }} | {{ review.AS.first.fare }} | {{ review.AS.first.normal }} | {{ review.AS.first.gap }} | {{ review.AS.first.year_ago }} |
| Allegiant | {{ review.G4.first.route }} | {{ review.G4.first.fare }} | {{ review.G4.first.normal }} | {{ review.G4.first.gap }} | {{ review.G4.first.year_ago }} |
| American | {{ review.AA.first.route }} | {{ review.AA.first.fare }} | {{ review.AA.first.normal }} | {{ review.AA.first.gap }} | {{ review.AA.first.year_ago }} |
| Avelo | {{ review.XP.first.route }} | {{ review.XP.first.fare }} | {{ review.XP.first.normal }} | {{ review.XP.first.gap }} | {{ review.XP.first.year_ago }} |
| Breeze | {{ review.MX.first.route }} | {{ review.MX.first.fare }} | {{ review.MX.first.normal }} | {{ review.MX.first.gap }} | {{ review.MX.first.year_ago }} |
| Delta | {{ review.DL.first.route }} | {{ review.DL.first.fare }} | {{ review.DL.first.normal }} | {{ review.DL.first.gap }} | {{ review.DL.first.year_ago }} |
| Frontier | {{ review.F9.first.route }} | {{ review.F9.first.fare }} | {{ review.F9.first.normal }} | {{ review.F9.first.gap }} | {{ review.F9.first.year_ago }} |
| JetBlue | {{ review.B6.first.route }} | {{ review.B6.first.fare }} | {{ review.B6.first.normal }} | {{ review.B6.first.gap }} | {{ review.B6.first.year_ago }} |
| Southwest | {{ review.WN.first.route }} | {{ review.WN.first.fare }} | {{ review.WN.first.normal }} | {{ review.WN.first.gap }} | {{ review.WN.first.year_ago }} |
| Sun Country | {{ review.SY.first.route }} | {{ review.SY.first.fare }} | {{ review.SY.first.normal }} | {{ review.SY.first.gap }} | {{ review.SY.first.year_ago }} |
| United | {{ review.UA.first.route }} | {{ review.UA.first.fare }} | {{ review.UA.first.normal }} | {{ review.UA.first.gap }} | {{ review.UA.first.year_ago }} |

**A big gap doesn't mean a price is wrong.** The file doesn't show the cabin, the day or the time of a flight. A route with a lot of first class seats will look high, and a new route on an opening sale will look low. {{ review.same_side }} of the marked routes that also flew a year earlier were on the same side of normal then, so these gaps tend to last.

### Allegiant charges late buyers less

At the other {{ late.others }} airlines I checked, people who bought in the last 21 days paid {{ late.others_low }} to {{ late.others_high }} more than people who bought 22 to 90 days ahead, on the same routes in the same months. At Allegiant they paid {{ late.G4.less }} less.

It looks real. I checked the ways it could be a quirk of the data:

- **Bags or bundles hidden in early tickets:** no. The tax fits a plain fare in all three windows.
- **A different mix of routes or tickets:** no. Late was cheaper on {{ late.G4.lower }} of routes and months, for one-way tickets and round trips alike.
- **Windows filed backwards:** no. La Crosse to Mesa went on sale [80 days before its first flight](https://ir.allegiantair.com/news/news-details/2025/Allegiant-Adds-30-New-Nonstop-Routes-Entering-Four-New-Markets/default.aspx), so few of that month's tickets could be early ones. {{ allegiant.new_route.late }} are filed as late and {{ allegiant.new_route.early }} as early.

The gap almost closes in November and December ({{ allegiant.202511.gap }} and {{ allegiant.202512.gap }}) and is widest in August ({{ allegiant.202608.gap }}). I can't say why Allegiant prices this way. It isn't just a discount on empty planes, since the gap is wider on routes that fly fuller, though cheap late seats may be what fills them. Early buyers may also be picking the busiest days, and the file has no day of travel to check that with.

## How the forecast works

The change from last month is split in two. The first part is the airline's: what its fares did in that booking window a year earlier, and what the government's two airfare price indexes say about the month. Those indexes come out before the tickets do. The second part is the route's own, from a regression on ten inputs such as how full its flights ran at that time in past years.

I picked the regression over gradient boosting and a blend of the two from its score on late 2025, before I scored any month of 2026. The blend ended up slightly ahead of it in 2026 ({{ test.all.blend }}). I kept the regression, because switching now would be choosing after the fact. The saved forecast holds all three, so they all get graded.

## How the numbers are checked

- I wrote the [plan](docs/plan.md) before any analysis code. It has the definitions, the rule for deciding whether the model adds anything, and a log of every change since, marked if I'd seen a result first.
- One test replaces everything after a forecast's cutoff with random numbers and makes sure no forecast changes. Another does that to a route's own fares and makes sure its normal fare doesn't move.
- Every result on this page comes from [RESULTS.md](RESULTS.md), which the code writes. A test fails if they don't match.
- The government reissues old months. For {{ reissues.months }} months I compared an earlier release with the newest one, and even in the month that changed most, fares moved by an average of {{ reissues.largest }}.

## Limits

- These are fares people paid, taxes included, without bag or seat fees. Nothing here predicts the price of one flight.
- Only nonstop trips on one airline count: one-way tickets, and half of each round trip. Tickets under $15 each way are left out too ({{ data.awards_share }}), since they're probably award travel.
- So are the {{ data.marked_share }} of tickets a field in the file marks, which are mostly very expensive. With them, the average fare would be {{ data.fare_with_marked }} and not {{ data.fare }}. After all the cuts, {{ data.kept_share }} of {{ data.tickets_millions }} tickets are left.
- **The October forecast counts Frontier's flight passes as fares.** Its pass books a flight for a cent plus taxes. Those were {{ passes.frontier_late_share }} of its late tickets in September and pulled that average from {{ passes.frontier_late_fare_without }} down to {{ passes.frontier_late_fare_with }}. I found this after saving the forecast, so it stays as it is and gets graded the same way. The normal fares leave them out.
- A forecast needs 100 sampled passengers in the last month, so small routes are missing.
- Fifteen months of data is short. The model has seen most months of the year only once.
- The test follows today's schedule, one month at a time, and uses the price indexes as they stand now. In early 2026 the tickets came out in batches, and some index values may have been revised since.

The plan also covers how people respond to price and what happened to fares when Spirit stopped flying. Those parts aren't done yet.

## Run it

You need Python 3.11. The tests run on made-up fares and small samples, with no downloads.

```
python -m venv .venv
.venv/Scripts/python -m pip install -c constraints.txt -e ".[dev]"
.venv/Scripts/python -m pytest
.venv/Scripts/python -m fares check
```

On macOS and Linux it's `.venv/bin/python`. `python -m fares --help` lists the commands that download the tickets, build the fares, run the test and save a forecast. The names of the ticket files used are in [`releases`](releases).

## Credit

The tickets are the [Origin and Destination Survey](https://www.bts.gov/topics/airlines-and-airports/origin-and-destination-survey-data-product) from the Bureau of Transportation Statistics, which also publishes the flight and seat counts. The price indexes are from the [Bureau of Labor Statistics](https://www.bls.gov/). [Alexander Luttmann](https://doi.org/10.2139/ssrn.7166900) has already used these tickets to show how fares rise as a trip gets closer, and [Donna and Guler](https://dx.doi.org/10.2139/ssrn.7191701) have studied Spirit's shutdown.
