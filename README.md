# Airfare forecasts

About ten weeks after each month ends, the U.S. government publishes 40% of the tickets people flew on that month. I forecast the average fares in that file before it comes out, and save the forecast with its date so anyone can grade it.

**The first forecast is for October 2026.** I saved it on December 28, 2026, and the government should publish October's tickets around January 15, 2027. It has 9,712 fares on 2,904 routes, each for one airline, one route and one booking window. I expect them to average $272 each way, up from $262 in September (+3.6%).

| Bought | September | October forecast | Change |
|---|---|---|---|
| 0 to 21 days before the trip | $310 | $320 | +3.0% |
| 22 to 90 days | $215 | $225 | +5.0% |
| 91 days or more | $233 | $236 | +1.3% |

Averages use September's passengers. The [forecast](forecasts/2026-10/forecast.csv) has a range for each fare, and its [record](forecasts/2026-10/record.json) lists the files it was made from. The forecast's SHA-256 is `7c6bf9cba09ff9cc87b249212e318581f31ea39f4019ab5050d6930d425cb61e`.

## How well it did in the test

**The model beat both simple rules, by a small amount.** I forecast January to September 2026 one month at a time. Each forecast used only the tickets from earlier months and price indexes that come out before that month's tickets do. The model missed by 8.86% on average. Guessing last month's fare missed by 9.70%. In dollars that's $18.93 a ticket against $20.53.

The harder rule takes last month's fare and moves it by what the airline's fares did at the same time a year earlier. The data starts in July 2025, so that rule only works for August and September. There it missed by 7.06%, and the model missed by 6.62%.

| 2026 | Last month's fare | Moved by last year's change | Model | Fares graded |
|---|---|---|---|---|
| January | 14.19% |  | 14.10% | 10,006 |
| February | 10.46% |  | 9.85% | 8,943 |
| March | 12.21% |  | 10.46% | 9,382 |
| April | 10.02% |  | 10.07% | 9,801 |
| May | 9.82% |  | 8.84% | 9,554 |
| June | 9.06% |  | 8.34% | 9,970 |
| July | 6.06% |  | 5.87% | 10,775 |
| August | 8.88% | 6.59% | 6.45% | 10,789 |
| September | 7.53% | 7.55% | 6.79% | 9,795 |
| All nine | 9.70% | | **8.86%** | 89,015 |

These are average misses in percent, weighted by passengers. The model's lead is 0.84 points over last month's fare (95% interval 0.57 to 1.14 points) and 0.44 points over the moved fare (0.17 to 0.73 points). A perfect forecast would still miss by about 1.1%, because each published fare is an average over a sample.

- **January was the worst month.** Fares dropped after the holidays, there was no earlier January to learn from, and the model called fares too high (+11.1% on average). It did worse than last month's fare in April.
- **The ranges are uneven.** They're meant to hold the real fare 80% of the time. They held 83% overall, and 66% in January.
- **Some airlines are harder.** The average miss was 6.9% at American and 19.9% at Allegiant.
- **Two of the nine months weren't a surprise.** I had seen how the simple rules did in August and September before I wrote the plan. October is the first clean test.

## What should a seat cost?

**I also work out a normal fare for each route, from what similar routes cost.** A model predicts it from distance, month, the airlines on the route, seats, airport size and how much of the traffic is vacation travel. It never sees the route it's predicting. On 3,646 airport pairs it missed by 11.7% on average, against 16.6% for a plain curve of fare against distance.

The [full table](results/routes_against_normal.csv) compares 4,538 airline routes with their normal fares for July to September 2026, and marks the 25 furthest off at each airline as worth a look. This is the furthest one at each:

| Airline | Route | Fare | Normal | Gap | Gap a year earlier |
|---|---|---|---|---|---|
| Alaska | Honolulu to Pago Pago | $783 | $381 | +106% | +111% |
| Allegiant | Fort Lauderdale to Huntsville | $29 | $80 | -64% | none |
| American | New York JFK to Orange County | $681 | $407 | +67% | +66% |
| Avelo | Wilmington, N.C. to Tampa | $63 | $102 | -39% | -9% |
| Breeze | Washington Dulles to Ogdensburg, N.Y. | $45 | $102 | -56% | -65% |
| Delta | Brainerd, Minn. to Minneapolis | $152 | $260 | -42% | -42% |
| Frontier | Las Vegas to Ontario, Calif. | $136 | $86 | +58% | +12% |
| JetBlue | San Juan to St. Croix | $118 | $259 | -55% | -70% |
| Southwest | San Diego to Santa Rosa | $137 | $219 | -37% | none |
| Sun Country | Austin to Minneapolis | $128 | $183 | -30% | -14% |
| United | Guam to Honolulu | $1,513 | $737 | +105% | +126% |

**A big gap doesn't mean a price is wrong.** The file doesn't show the cabin, the day or the time of a flight. A route with a lot of first class seats will look high, and a new route on an opening sale will look low. 89% of the marked routes that also flew a year earlier were on the same side of normal then, so these gaps tend to last.

### Allegiant charges late buyers less

At the other 11 airlines I checked, people who bought in the last 21 days paid 28% to 70% more than people who bought 22 to 90 days ahead, on the same routes in the same months. At Allegiant they paid 23% less.

It looks real. I checked the ways it could be a quirk of the data:

- **Bags or bundles hidden in early tickets:** no. The tax fits a plain fare in all three windows.
- **A different mix of routes or tickets:** no. Late was cheaper on 89% of routes and months, for one-way tickets and round trips alike.
- **Windows filed backwards:** no. La Crosse to Mesa went on sale [80 days before its first flight](https://ir.allegiantair.com/news/news-details/2025/Allegiant-Adds-30-New-Nonstop-Routes-Entering-Four-New-Markets/default.aspx), so few of that month's tickets could be early ones. 69% are filed as late and 3% as early.

The gap almost closes in November and December (-5% and -4%) and is widest in August (-39%). I can't say why Allegiant prices this way. It isn't just a discount on empty planes, since the gap is wider on routes that fly fuller, though cheap late seats may be what fills them. Early buyers may also be picking the busiest days, and the file has no day of travel to check that with.

## How the forecast works

The change from last month is split in two. The first part is the airline's: what its fares did in that booking window a year earlier, and what the government's two airfare price indexes say about the month. Those indexes come out before the tickets do. The second part is the route's own, from a regression on ten inputs such as how full its flights ran at that time in past years.

I picked the regression over gradient boosting and a blend of the two from its score on late 2025, before I scored any month of 2026. The blend ended up slightly ahead of it in 2026 (8.82%). I kept the regression, because switching now would be choosing after the fact. The saved forecast holds all three, so they all get graded.

## How the numbers are checked

- I wrote the [plan](docs/plan.md) before any analysis code. It has the definitions, the rule for deciding whether the model adds anything, and a log of every change since, marked if I'd seen a result first.
- One test replaces everything after a forecast's cutoff with random numbers and makes sure no forecast changes. Another does that to a route's own fares and makes sure its normal fare doesn't move.
- Every result on this page comes from [RESULTS.md](RESULTS.md), which the code writes. A test fails if they don't match.
- The government reissues old months. For 6 months I compared an earlier release with the newest one, and even in the month that changed most, fares moved by an average of 0.06%.

## Limits

- These are fares people paid, taxes included, without bag or seat fees. Nothing here predicts the price of one flight.
- Only nonstop trips on one airline count: one-way tickets, and half of each round trip. Tickets under $15 each way are left out too (6.7%), since they're probably award travel.
- So are the 0.4% of tickets a field in the file marks, which are mostly very expensive. With them, the average fare would be $242 and not $237. After all the cuts, 64.2% of 194 million tickets are left.
- **The October forecast counts Frontier's flight passes as fares.** Its pass books a flight for a cent plus taxes. Those were 20% of its late tickets in September and pulled that average from $159 down to $131. I found this after saving the forecast, so it stays as it is and gets graded the same way. The normal fares leave them out.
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
