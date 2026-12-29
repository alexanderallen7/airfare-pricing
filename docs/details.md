# The details

This is the long version of the [README](../README.md): every result with its interval, how the forecast works, how the numbers are checked, and all the limits. The [site](https://alexanderallen7.github.io/airfare-pricing/) has most of it with charts.

**The current forecast is for October 2026.** I saved and timestamped it on December 28, 2026, and it's been public here since December 29, 2026, before the government released that month's tickets. The real fares should be out around January 15, 2027. It has 9,707 fares on 2,904 routes, each for one airline, one route and one booking window. Together they average $274 each way, against $265 in September (+3.6%).

| Bought | September | October forecast | Change |
|---|---|---|---|
| 0 to 21 days before the trip | $316 | $326 | +3.0% |
| 22 to 90 days | $215 | $226 | +5.0% |
| 91 days or more | $233 | $236 | +1.2% |

Averages use September's passengers. The overall change is less certain than it looks: in the test below, the model's average over all tickets was off by 3.9% in a typical month, though by 1.0% or less in the last three. The forecast covers 27 airline codes, including small operators.

The [forecast](../forecasts/2026-10-clean/forecast.csv) has a range for each fare, and its [record](../forecasts/2026-10-clean/record.json) lists the files it was made from. The [proof](../forecasts/2026-10-clean/forecast.csv.ots) is an [OpenTimestamps](https://opentimestamps.org/) file, which ties the forecast to a Bitcoin block from around the time I saved it. Right now it's in Bitcoin block 982,091. The forecast's SHA-256 is `cd869b88f31588d2ea4a8b8bf67a8c2c2d667096ce8ad98d1c737b8593a982f5`.

## Every saved forecast

| Forecast | Saved | Model | Last month's fare | Moved by last year's change | Ranges held |
|---|---|---|---|---|---|
| October 2026 (superseded) | December 28, 2026 | due January 15, 2027 | | | |
| October 2026 | December 28, 2026 | due January 15, 2027 | | | |

Those are average misses, so lower is better. No saved forecast has been graded yet. The first grade comes when October 2026's tickets are out. A saved forecast is never changed, and a test fails if one is.

**October 2026 has two forecasts, and the second is the main one.** I saved the [first one](../forecasts/2026-10/forecast.csv) earlier the same day. Then I found that its table of fares counted tickets that aren't fares, mostly Frontier's flight pass, which books a flight for a cent plus taxes. Those were 20% of Frontier's late tickets in September. The first forecast has Frontier's late fares at $131, and the [main one](../forecasts/2026-10-clean/forecast.csv) has them at $158. The first is marked superseded and still gets graded, on the table it was made from.

## How well it did in the test

**The model beat last month's fare by a little. It also beat a harder rule, but that win isn't settled.** I forecast January to September 2026 one month at a time. Each forecast used only the tickets from earlier months and price indexes that come out before that month's tickets do. The model missed by 8.85% on average. Guessing last month's fare missed by 9.69%. In dollars that's $19.04 a ticket against $20.66.

The harder rule takes last month's fare and moves it by what the airline's fares did at the same time a year earlier. The data starts in July 2025, so that rule only works for August and September. There it missed by 7.01%, and the model missed by 6.59%.

**Don't lean hard on that second win.** It rests on two months, with leads of 0.12 points and 0.75 points, and I'd seen how the simple rules did in both before I wrote the plan. Two of the model's settings also only matter when there's a year-earlier month to use, so I set them by judgment and no earlier month could check them. This is what other settings would have given. I ran these after the test:

| Weight on how the airline differed a year earlier | Weight on how the route differed a year earlier | Model's miss, August and September |
|---|---|---|
| 0.7 | 0.3 | 6.59% (used) |
| 1 | 0 | 6.71% |
| 0.5 | 0 | 6.77% |
| 0 | 0 | 7.05% (loses to the rule) |
| 1 | 1 | 7.50% (loses to the rule) |

The win over last month's fare is sturdier. Counting each month as a single observation, the lead is 0.83 points (95% interval 0.22 to 1.43 points).

| 2026 | Last month's fare | Moved by last year's change | Model | Model, first table |
|---|---|---|---|---|
| January | 14.15% |  | 14.04% | 14.10% |
| February | 10.40% |  | 9.78% | 9.85% |
| March | 12.17% |  | 10.41% | 10.46% |
| April | 10.00% |  | 10.06% | 10.07% |
| May | 9.82% |  | 8.84% | 8.84% |
| June | 9.17% |  | 8.44% | 8.34% |
| July | 6.12% |  | 5.89% | 5.87% |
| August | 8.74% | 6.50% | 6.37% | 6.45% |
| September | 7.53% | 7.56% | 6.81% | 6.79% |
| All nine | 9.69% | | **8.85%** | 8.86% |

These are average misses in percent, weighted by passengers, over 89,064 fares. The intervals below treat each airline's month as separate, which makes them narrower than they should be. **The clean table came second:** I had already run the test on the first table when I made it, so its scores confirm the first ones and aren't a fresh test. The model passed on both. Its lead on the clean table is 0.84 points over last month's fare (95% interval 0.57 to 1.14 points) and 0.43 points over the moved fare (0.15 to 0.71 points). On the first table those leads were 0.84 points and 0.44 points. A perfect forecast would still miss by about 1.1%, because each published fare is an average over a sample.

- **January was the worst month.** Fares dropped after the holidays, there was no earlier January to learn from, and the model called fares 10.9% too high on average. It did slightly worse than last month's fare in April.
- **The ranges are uneven.** They're meant to hold the real fare 80% of the time. They held 83% overall, and 66% in January.
- **Some airlines are harder.** The average miss was 6.9% at American and 19.8% at Allegiant.
- **Two of the nine months weren't a surprise.** I had seen how the simple rules did in August and September before I wrote the plan. October 2026 is the first clean test.

## What should a seat cost?

**I also work out a normal fare for each route, from what the same airline charges on similar routes.** A model predicts it from the airline, distance, month, the airlines on the route, seats, airport size and how much of the traffic is vacation travel. It never sees the route it's predicting. On 3,646 airport pairs it missed by 11.7% on average, against 16.6% for a plain curve of fare against distance.

The [full table](../results/routes_against_normal.csv) compares 4,538 airline routes with their normal fares for July to September 2026, and marks the 25 furthest off at each airline as worth a look. This is the furthest one at each:

| Airline | Route | Fare | Normal | Gap | Gap a year earlier |
|---|---|---|---|---|---|
| Alaska | Honolulu to Pago Pago, American Samoa | $783 | $381 | +106% | +111% |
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

**By dollars, the list looks different.** A [second view](../results/routes_by_dollars.csv) has the 100 routes furthest from normal in dollars, and only 16 of them are on the percentage list. The top five:

| Airline | Route | Fare | Normal | Gap | Dollars from normal, July to September |
|---|---|---|---|---|---|
| Delta | New York JFK to Los Angeles | $549 | $434 | +26% | +$16.9 million |
| American | New York JFK to Los Angeles | $562 | $387 | +45% | +$15.1 million |
| United | Newark to San Francisco | $519 | $442 | +17% | +$13.5 million |
| Delta | New York JFK to San Francisco | $541 | $424 | +28% | +$11.8 million |
| American | New York JFK to San Francisco | $562 | $377 | +49% | +$8.1 million |

**A big gap doesn't mean a price is wrong.** The file doesn't show the cabin, the day or the time of a flight. A route with a lot of first class seats will look high, and a new route on an opening sale will look low. Brainerd and Ogdensburg are in a [program](https://www.transportation.gov/policy/aviation-policy/small-community-rural-air-service/essential-air-service) that pays airlines to serve small towns, and island routes like Guam and St. Croix have few others to compare with. 89% of the marked routes that also flew a year earlier were on the same side of normal then, so these gaps tend to last.

The site [works through three of these routes](https://alexanderallen7.github.io/airfare-pricing/three-routes.html): Delta from Atlanta to Detroit, American from New York JFK to Los Angeles, and Breeze from Orlando to Raleigh-Durham.

### Allegiant charges late buyers less

At the other 11 airlines I checked, people who bought in the last 21 days paid 28% to 70% more than people who bought 22 to 90 days ahead, on the same routes in the same months. At Allegiant they paid 23% less.

It looks real. I checked the ways it could be a quirk of the data:

- **Bags or bundles hidden in early tickets:** no. The tax fits a plain fare in all three windows.
- **A different mix of routes or tickets:** no. Late was cheaper on 89% of routes and months, for one-way tickets and round trips alike.
- **Windows filed backwards:** no. La Crosse to Mesa went on sale [80 days before its first flight](https://ir.allegiantair.com/news/news-details/2025/Allegiant-Adds-30-New-Nonstop-Routes-Entering-Four-New-Markets/default.aspx), so few of that month's tickets could be early ones. 69% are filed as late and 3% as early.

The gap almost closes in November and December (-5% and -4%) and is widest in August (-39%). I can't say why Allegiant prices this way. It isn't just a discount on empty planes, since the gap is wider on routes that fly fuller, though cheap late seats may be what fills them. Early buyers may also be picking the busiest days, and the file has no day of travel to check that with.

## When a rival comes or goes

**When an airline started a route it hadn't flown the year before, the others got cheaper.** On 71 routes, the other airlines' fares fell 4.5% for people buying in the last 21 days (95% interval -7.0% to -2.0%) and 4.9% for people buying 22 to 90 days ahead (-7.0% to -2.8%). That's next to similar routes where the airlines stayed the same. Airlines coming back for the season didn't have that effect, and there are more of them. With every entry together, there's no clear change for late buyers (-0.9%) or 22 to 90 days ahead (+0.4%), and fares for people who bought 91 days or more ahead rose 3.8%. I'd set the split between new and seasonal before comparing any fares.

**After Spirit stopped flying in May 2026, the other airlines on its routes didn't clearly raise fares more than they did elsewhere.** On 108 routes the difference was +1.3% for late buyers (-2.9% to +5.5%) and +2.9% for people buying 22 to 90 days ahead (-1.4% to +7.4%), so a rise of several percent can't be ruled out. The second number is weaker, because fares on those routes were already moving differently the winter before. People on those routes did end up paying more, because Spirit's cheap tickets were gone. With Spirit counted, the average fare 22 to 90 days ahead rose 10.0% more than on similar routes. I couldn't tell whether late buyers were hit harder than early ones.

**When an airline left a route for good, I found no effect I'd trust.** Late fares at the others ended up 2.3% higher than on similar routes, but they'd been climbing faster before it left.

## Selling one flight three ways

**In a simulation, the best fare for each booking window earned 1.6% more than today's average fares, and letting the fare follow the seats left earned 2.8% more.** One fare for everyone earned 2.8% less. The flight is made up: 128 seats, 79% of them filled at today's fares. If buyers are more sensitive to price, the gains are 0.3% and 5.1%. If they're less sensitive, even one flat fare beats today's by 6.0%. That says every fare should go up, so it's probably not how one airline's buyers behave.

**How sensitive buyers are comes from published studies, because I couldn't measure it.** The plan was to compare long and short routes as jet fuel went from $2.03 a gallon in January to $3.93 in April. From one month to the next, fares barely followed fuel that way. The test I'd set for a usable answer needed a strength of 10, and the best of the three booking windows got 3.2. A second way, using the seats rivals add, passed that test for tickets bought 22 days or more ahead but said people buy more when fares go up, which is wrong. The simulator page has all the estimates, and I report it as a null.

## How big would a price test have to be?

**Too big to do the simple way.** Suppose an airline raised fares $5 on half its routes for 12 weeks. Passengers on a route swing so much from month to month that none of the 11 airlines has enough routes to see the effect. American would need 5,862 and has 845. Turning the change on and off each week on the same routes brings that down to 188, and 9 of the 11 airlines have enough routes for it. It only works if one week's price doesn't change the next week's sales, and an airline would have to count bookings by the day they were made. The file only shows who flew each month.

## The workbook, the site and the queries

The [Excel workbook](../excel/Route_Pricing_Workbook.xlsx) lets you pick an airline and route, see how much of its revenue change came from fares, passengers and when people bought, and try new fares. I compared 9,296 of its numbers on 396 routes with the same sums in Python, and they match.

The website has the forecasts, every route's fares, the review list, the simulator and the test planner. `python -m fares site` builds it into `_site`. The simulator and planner run in the browser, and a test checks them against Python.

A [scheduled job](../.github/workflows/update.yml) looks for new tickets every day. When they land it grades the saved forecast, saves the next one, timestamps it and rebuilds the pages. `python -m fares update` does the same from a laptop.

## How the forecast works

The change from last month is split in two. The first part is the airline's: what its fares did in that booking window a year earlier, and what the government's two airfare price indexes say about the month. Those indexes come out before the tickets do, and they help a little: without them the model would have missed by 9.02% over the nine months and 6.62% over August and September. The second part is the route's own, from a regression on ten inputs such as how full its flights ran at that time in past years.

I picked the regression over gradient boosting and a blend of the two from its score on September to December 2025, before I scored any month of 2026. The blend ended up slightly ahead of it in 2026 (8.81%). I kept the regression, because switching now would be choosing after the fact. The saved forecast holds all three, so they all get graded.

## How the numbers are checked

- I wrote the [plan](plan.md) before any analysis code. It has the definitions, the rule for deciding whether the model adds anything, and a log of every change since, marked if I'd seen a result first.
- The grading was tried on September. A forecast made from what was public before that month's tickets came out, graded by the command October will use, missed by 6.81% on the clean table and 6.79% on the first, the same as the test.
- One test replaces everything after a forecast's cutoff with random numbers and makes sure no forecast changes. Another does that to a route's own fares and makes sure its normal fare doesn't move.
- Six [queries](../sql) work out the main results again in SQL, written separately from the Python. One rebuilds the fares table from the raw tickets. The others start from the Python's tables and take its forecasts and normal fares as given, so they check the sums and not the models. A test runs them on the real tickets and compares 143 numbers with the registry.
- Every result on this page comes from [RESULTS.md](../RESULTS.md), which the code writes. A test fails if they don't match.
- The government reissues old months. For 6 months I compared an earlier release with the newest one, and even in the month that changed most, fares moved by an average of 0.06%.

## All the limits

- These are fares people paid, taxes included, without bag or seat fees. Nothing here predicts the price of one flight.
- Only nonstop trips on one airline count: one-way tickets, and half of each round trip. The 28.3% of tickets with a connection or a second airline are left out, so passengers and revenue are lower than a route's totals. Tickets under $15 each way are left out too (6.7%), since they're probably award travel.
- So are the 0.4% of tickets a field in the file marks, which are mostly very expensive. With them, the average fare on the first table would be $242 and not $237. It matters most on routes with a lot of premium seats: from New York JFK to Los Angeles the mark takes out 4% of American's tickets, averaging $3,079, so the dollar gaps on those routes are probably understated. After every cut on this list, 123,834,221 of 193,977,326 tickets are left.
- **Near-zero fares are left out too**, meaning tickets of $15 or more each way where the airline's own part is under $1 and the rest is tax. There were 958,840: 570,143 at Frontier (its flight pass), 274,552 at Delta, 46,596 at Southwest, 23,695 at JetBlue, 22,825 at Allegiant and 10,205 at Alaska. Delta's look like companion tickets, but the file doesn't say.
- Half a round trip isn't priced like a one-way ticket. The extra cost of buying late shows up in both: 55% for one-way tickets and 41% for round trips, leaving out Allegiant.
- The last booking window is 21 days wide, so a jump at 14 or 7 days can't be seen.
- A forecast needs 100 sampled passengers in the last month, so small routes are missing.
- The data starts in July 2025, so the model has seen most months of the year only once.
- The published ranges for how people respond to price are for a whole market. If one airline raises fares and its rivals don't, it will lose more passengers than they say.
- The simulator leaves out rivals, connections, overbooking and people who wait for a better price. A real airline knows its demand less well than the simulated one does, so real gains would be smaller.
- An airline counts as having flown a route the year before if it had even one flight there in the same months, so some of the routes called new or lasting are close calls.
- The route comparisons show what happened next to similar routes. Something else that changed on those routes at the same time would be counted too.
- The test follows today's schedule, one month at a time, and uses the price indexes as they stand now. In early 2026 the tickets came out in batches, and some index values may have been revised since.

## Credit

The names of the ticket files used are in [`releases`](../releases). The tickets are the [Origin and Destination Survey](https://www.bts.gov/topics/airlines-and-airports/origin-and-destination-survey-data-product) from the Bureau of Transportation Statistics, which also publishes the flight and seat counts. The price indexes are from the [Bureau of Labor Statistics](https://www.bls.gov/). [Alexander Luttmann](https://doi.org/10.2139/ssrn.7166900) has already used these tickets to show how fares rise as a trip gets closer, and [Donna and Guler](https://dx.doi.org/10.2139/ssrn.7191701) have studied the routes Spirit left before it shut down. [DJ Bracken](https://zenodo.org/records/24044514) has a working paper on the shutdown itself. The idea of pricing by the seats left goes back to Gallego and van Ryzin (1994), and [Kevin Williams](https://cowles.yale.edu/sites/default/files/2022-09/d2103-r.pdf) measured it on real flights. The ranges for how people respond to price are from Gillen, Morrison and Stewart, as reported by [InterVISTAS](https://www.iata.org/en/iata-repository/publications/economic-reports/estimating-air-travel-demand-elasticities---by-intervistas).
