# The details

This is the long version of the [README](../README.md): every result with its interval, how the forecast works, how the numbers are checked, and all the limits. The [site](https://alexanderallen7.github.io/airfare-pricing/) has most of it with charts.

**The current forecast is for {{ current.month_name }}.** I saved and timestamped it on {{ current.saved_on }}, and it's been public here since {{ current.public_on }}, before the government released that month's tickets. {{ current.when }} It has {{ current.groups }} fares on {{ current.routes }} routes, each for one airline, one route and one booking window. Together they average {{ current.all.fare }} each way, against {{ current.all.last_month }} in {{ current.last_month_short }} ({{ current.all.change }}).

| Bought | {{ current.last_month_short }} | {{ current.month_short }} forecast | Change |
|---|---|---|---|
| 0 to 21 days before the trip | {{ current.late.last_month }} | {{ current.late.fare }} | {{ current.late.change }} |
| 22 to 90 days | {{ current.middle.last_month }} | {{ current.middle.fare }} | {{ current.middle.change }} |
| 91 days or more | {{ current.early.last_month }} | {{ current.early.fare }} | {{ current.early.change }} |

Averages use {{ current.last_month_short }}'s passengers. The overall change is less certain than it looks: in the test below, the model's average over all tickets was off by {{ clean.scores.level }} in a typical month, though by {{ clean.scores.level_recent }} or less in the last three. The forecast covers {{ current.airlines }} airline codes, including small operators.

The [forecast](../forecasts/{{ current.name }}/forecast.csv) has a range for each fare, and its [record](../forecasts/{{ current.name }}/record.json) lists the files it was made from. The [proof](../forecasts/{{ current.name }}/forecast.csv.ots) is an [OpenTimestamps](https://opentimestamps.org/) file, which ties the forecast to a Bitcoin block from around the time I saved it. Right now it's {{ current.proof }}. The forecast's SHA-256 is `{{ current.sha256 }}`.

## Every saved forecast

[[ scores ]]

Those are average misses, so lower is better. {{ scores.note }} A saved forecast is never changed, and a test fails if one is.

**October 2026 has two forecasts, and the second is the main one.** I saved the [first one](../forecasts/2026-10/forecast.csv) earlier the same day. Then I found that its table of fares counted tickets that aren't fares, mostly Frontier's flight pass, which books a flight for a cent plus taxes. Those were {{ near_zero.frontier_late_share }} of Frontier's late tickets in September. The first forecast has Frontier's late fares at {{ forecast.2026-10.frontier_late }}, and the [main one](../forecasts/2026-10-clean/forecast.csv) has them at {{ forecast.2026-10-clean.frontier_late }}. The first is marked superseded and still gets graded, on the table it was made from.

## How well it did in the test

**The model beat last month's fare by a little. It also beat a harder rule, but that win isn't settled.** I forecast January to September 2026 one month at a time. Each forecast used only the tickets from earlier months and price indexes that come out before that month's tickets do. The model missed by {{ clean.test.all.regression }} on average. Guessing last month's fare missed by {{ clean.test.all.last_month }}. In dollars that's {{ clean.scores.regression.dollars }} a ticket against {{ clean.scores.last_month.dollars }}.

The harder rule takes last month's fare and moves it by what the airline's fares did at the same time a year earlier. The data starts in July 2025, so that rule only works for August and September. There it missed by {{ clean.test.second.moved }}, and the model missed by {{ clean.test.second.regression }}.

**Don't lean hard on that second win.** It rests on two months, with leads of {{ clean.months.moved.202608 }} and {{ clean.months.moved.202609 }}, and I'd seen how the simple rules did in both before I wrote the plan. Two of the model's settings also only matter when there's a year-earlier month to use, so I set them by judgment and no earlier month could check them. This is what other settings would have given. I ran these after the test:

| Weight on how the airline differed a year earlier | Weight on how the route differed a year earlier | Model's miss, August and September |
|---|---|---|
| 0.7 | 0.3 | {{ clean.test.second.regression }} (used) |
| 1 | 0 | {{ clean.weights.no_route_past }} |
| 0.5 | 0 | {{ clean.weights.half }} |
| 0 | 0 | {{ clean.weights.none }} (loses to the rule) |
| 1 | 1 | {{ clean.weights.all }} (loses to the rule) |

The win over last month's fare is sturdier. Counting each month as a single observation, the lead is {{ clean.months.last_month.lead }} (95% interval {{ clean.months.last_month.interval }}).

| 2026 | Last month's fare | Moved by last year's change | Model | Model, first table |
|---|---|---|---|---|
| January | {{ clean.test.202601.last_month }} |  | {{ clean.test.202601.regression }} | {{ first.test.202601.regression }} |
| February | {{ clean.test.202602.last_month }} |  | {{ clean.test.202602.regression }} | {{ first.test.202602.regression }} |
| March | {{ clean.test.202603.last_month }} |  | {{ clean.test.202603.regression }} | {{ first.test.202603.regression }} |
| April | {{ clean.test.202604.last_month }} |  | {{ clean.test.202604.regression }} | {{ first.test.202604.regression }} |
| May | {{ clean.test.202605.last_month }} |  | {{ clean.test.202605.regression }} | {{ first.test.202605.regression }} |
| June | {{ clean.test.202606.last_month }} |  | {{ clean.test.202606.regression }} | {{ first.test.202606.regression }} |
| July | {{ clean.test.202607.last_month }} |  | {{ clean.test.202607.regression }} | {{ first.test.202607.regression }} |
| August | {{ clean.test.202608.last_month }} | {{ clean.test.202608.moved }} | {{ clean.test.202608.regression }} | {{ first.test.202608.regression }} |
| September | {{ clean.test.202609.last_month }} | {{ clean.test.202609.moved }} | {{ clean.test.202609.regression }} | {{ first.test.202609.regression }} |
| All nine | {{ clean.test.all.last_month }} | | **{{ clean.test.all.regression }}** | {{ first.test.all.regression }} |

These are average misses in percent, weighted by passengers, over {{ clean.test.all.groups }} fares. The intervals below treat each airline's month as separate, which makes them narrower than they should be. **The clean table came second:** I had already run the test on the first table when I made it, so its scores confirm the first ones and aren't a fresh test. The model passed on both. Its lead on the clean table is {{ clean.decision.last_month.gap }} over last month's fare (95% interval {{ clean.decision.last_month.interval }}) and {{ clean.decision.moved.gap }} over the moved fare ({{ clean.decision.moved.interval }}). On the first table those leads were {{ first.decision.last_month.gap }} and {{ first.decision.moved.gap }}. A perfect forecast would still miss by about {{ clean.scores.unavoidable }}, because each published fare is an average over a sample.

- **January was the worst month.** Fares dropped after the holidays, there was no earlier January to learn from, and the model called fares {{ up clean.test.202601.signed }} too high on average. It did slightly worse than last month's fare in April.
- **The ranges are uneven.** They're meant to hold the real fare 80% of the time. They held {{ clean.ranges.held }} overall, and {{ clean.ranges.202601 }} in January.
- **Some airlines are harder.** The average miss was {{ clean.airline.AA.model }} at American and {{ clean.airline.G4.model }} at Allegiant.
- **Two of the nine months weren't a surprise.** I had seen how the simple rules did in August and September before I wrote the plan. October 2026 is the first clean test.

## What should a seat cost?

**I also work out a normal fare for each route, from what the same airline charges on similar routes.** A model predicts it from the airline, distance, month, the airlines on the route, seats, airport size and how much of the traffic is vacation travel. It never sees the route it's predicting. On {{ normal.routes }} airport pairs it missed by {{ normal.trees }} on average, against {{ normal.curve }} for a plain curve of fare against distance.

The [full table](../results/routes_against_normal.csv) compares {{ review.compared }} airline routes with their normal fares for July to September 2026, and marks the 25 furthest off at each airline as worth a look. This is the furthest one at each:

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

**By dollars, the list looks different.** A [second view](../results/routes_by_dollars.csv) has the {{ review.top_dollars }} routes furthest from normal in dollars, and only {{ review.top_dollars_marked }} of them are on the percentage list. The top five:

| Airline | Route | Fare | Normal | Gap | Dollars from normal, July to September |
|---|---|---|---|---|---|
| {{ review.dollars.1.airline }} | {{ review.dollars.1.route }} | {{ review.dollars.1.fare }} | {{ review.dollars.1.normal }} | {{ review.dollars.1.gap }} | {{ review.dollars.1.dollars }} |
| {{ review.dollars.2.airline }} | {{ review.dollars.2.route }} | {{ review.dollars.2.fare }} | {{ review.dollars.2.normal }} | {{ review.dollars.2.gap }} | {{ review.dollars.2.dollars }} |
| {{ review.dollars.3.airline }} | {{ review.dollars.3.route }} | {{ review.dollars.3.fare }} | {{ review.dollars.3.normal }} | {{ review.dollars.3.gap }} | {{ review.dollars.3.dollars }} |
| {{ review.dollars.4.airline }} | {{ review.dollars.4.route }} | {{ review.dollars.4.fare }} | {{ review.dollars.4.normal }} | {{ review.dollars.4.gap }} | {{ review.dollars.4.dollars }} |
| {{ review.dollars.5.airline }} | {{ review.dollars.5.route }} | {{ review.dollars.5.fare }} | {{ review.dollars.5.normal }} | {{ review.dollars.5.gap }} | {{ review.dollars.5.dollars }} |

**A big gap doesn't mean a price is wrong.** The file doesn't show the cabin, the day or the time of a flight. A route with a lot of first class seats will look high, and a new route on an opening sale will look low. Brainerd and Ogdensburg are in a [program](https://www.transportation.gov/policy/aviation-policy/small-community-rural-air-service/essential-air-service) that pays airlines to serve small towns, and island routes like Guam and St. Croix have few others to compare with. {{ review.same_side }} of the marked routes that also flew a year earlier were on the same side of normal then, so these gaps tend to last.

The site [works through three of these routes](https://alexanderallen7.github.io/airfare-pricing/three-routes.html): Delta from Atlanta to Detroit, American from New York JFK to Los Angeles, and Breeze from Orlando to Raleigh-Durham.

### Allegiant charges late buyers less

At the other {{ late.others }} airlines I checked, people who bought in the last 21 days paid {{ late.others_low }} to {{ late.others_high }} more than people who bought 22 to 90 days ahead, on the same routes in the same months. At Allegiant they paid {{ late.G4.less }} less.

It looks real. I checked the ways it could be a quirk of the data:

- **Bags or bundles hidden in early tickets:** no. The tax fits a plain fare in all three windows.
- **A different mix of routes or tickets:** no. Late was cheaper on {{ late.G4.lower }} of routes and months, for one-way tickets and round trips alike.
- **Windows filed backwards:** no. La Crosse to Mesa went on sale [80 days before its first flight](https://ir.allegiantair.com/news/news-details/2025/Allegiant-Adds-30-New-Nonstop-Routes-Entering-Four-New-Markets/default.aspx), so few of that month's tickets could be early ones. {{ allegiant.new_route.late }} are filed as late and {{ allegiant.new_route.early }} as early.

The gap almost closes in November and December ({{ allegiant.202511.gap }} and {{ allegiant.202512.gap }}) and is widest in August ({{ allegiant.202608.gap }}). I can't say why Allegiant prices this way. It isn't just a discount on empty planes, since the gap is wider on routes that fly fuller, though cheap late seats may be what fills them. Early buyers may also be picking the busiest days, and the file has no day of travel to check that with.

## When a rival comes or goes

**When an airline started a route it hadn't flown the year before, the others got cheaper.** On {{ rivals.new_entry.late.routes }} routes, the other airlines' fares fell {{ down rivals.new_entry.late }} for people buying in the last 21 days (95% interval {{ rivals.new_entry.late.interval }}) and {{ down rivals.new_entry.middle }} for people buying 22 to 90 days ahead ({{ rivals.new_entry.middle.interval }}). That's next to similar routes where the airlines stayed the same. Airlines coming back for the season didn't have that effect, and there are more of them. With every entry together, there's no clear change for late buyers ({{ rivals.entry.late }}) or 22 to 90 days ahead ({{ rivals.entry.middle }}), and fares for people who bought 91 days or more ahead rose {{ up rivals.entry.early }}. I'd set the split between new and seasonal before comparing any fares.

**After Spirit stopped flying in May 2026, the other airlines on its routes didn't clearly raise fares more than they did elsewhere.** On {{ rivals.spirit.late.routes }} routes the difference was {{ rivals.spirit.late }} for late buyers ({{ rivals.spirit.late.interval }}) and {{ rivals.spirit.middle }} for people buying 22 to 90 days ahead ({{ rivals.spirit.middle.interval }}), so a rise of several percent can't be ruled out. The second number is weaker, because fares on those routes were already moving differently the winter before. People on those routes did end up paying more, because Spirit's cheap tickets were gone. With Spirit counted, the average fare 22 to 90 days ahead rose {{ up rivals.spirit_route.middle }} more than on similar routes. I couldn't tell whether late buyers were hit harder than early ones.

**When an airline left a route for good, I found no effect I'd trust.** Late fares at the others ended up {{ up rivals.lasting_exit.late }} higher than on similar routes, but they'd been climbing faster before it left.

## Selling one flight three ways

**In a simulation, the best fare for each booking window earned {{ up sim.middle.ladder_over_today }} more than today's average fares, and letting the fare follow the seats left earned {{ up sim.middle.seats_over_today }} more.** One fare for everyone earned {{ down sim.middle.fixed_over_today }} less. The flight is made up: {{ sim.seats }} seats, {{ sim.full }} of them filled at today's fares. If buyers are more sensitive to price, the gains are {{ up sim.high.ladder_over_today }} and {{ up sim.high.seats_over_today }}. If they're less sensitive, even one flat fare beats today's by {{ up sim.low.fixed_over_today }}. That says every fare should go up, so it's probably not how one airline's buyers behave.

**How sensitive buyers are comes from published studies, because I couldn't measure it.** The plan was to compare long and short routes as jet fuel went from {{ demand.fuel.202601 }} a gallon in January to {{ demand.fuel.202604 }} in April. From one month to the next, fares barely followed fuel that way. The test I'd set for a usable answer needed a strength of 10, and the best of the three booking windows got {{ demand.late.fuel.F }}. A second way, using the seats rivals add, passed that test for tickets bought 22 days or more ahead but said people buy more when fares go up, which is wrong. The simulator page has all the estimates, and I report it as a null.

## How big would a price test have to be?

**Too big to do the simple way.** Suppose an airline raised fares $5 on half its routes for 12 weeks. Passengers on a route swing so much from month to month that none of the {{ planner.airlines }} airlines has enough routes to see the effect. American would need {{ planner.AA.split }} and has {{ planner.AA.routes }}. Turning the change on and off each week on the same routes brings that down to {{ planner.AA.switch }}, and {{ planner.switch_possible }} of the {{ planner.airlines }} airlines have enough routes for it. It only works if one week's price doesn't change the next week's sales, and an airline would have to count bookings by the day they were made. The file only shows who flew each month.

## The workbook, the site and the queries

The [Excel workbook](../excel/Route_Pricing_Workbook.xlsx) lets you pick an airline and route, see how much of its revenue change came from fares, passengers and when people bought, and try new fares. I compared {{ workbook.compared }} of its numbers on {{ workbook.compared_routes }} routes with the same sums in Python, and they match.

The website has the forecasts, every route's fares, the review list, the simulator and the test planner. `python -m fares site` builds it into `_site`. The simulator and planner run in the browser, and a test checks them against Python.

A [scheduled job](../.github/workflows/update.yml) looks for new tickets every day. When they land it grades the saved forecast, saves the next one, timestamps it and rebuilds the pages. `python -m fares update` does the same from a laptop.

## How the forecast works

The change from last month is split in two. The first part is the airline's: what its fares did in that booking window a year earlier, and what the government's two airfare price indexes say about the month. Those indexes come out before the tickets do, and they help a little: without them the model would have missed by {{ clean.no_index.all }} over the nine months and {{ clean.no_index.second }} over August and September. The second part is the route's own, from a regression on ten inputs such as how full its flights ran at that time in past years.

I picked the regression over gradient boosting and a blend of the two from its score on September to December 2025, before I scored any month of 2026. The blend ended up slightly ahead of it in 2026 ({{ clean.test.all.blend }}). I kept the regression, because switching now would be choosing after the fact. The saved forecast holds all three, so they all get graded.

## How the numbers are checked

- I wrote the [plan](plan.md) before any analysis code. It has the definitions, the rule for deciding whether the model adds anything, and a log of every change since, marked if I'd seen a result first.
- The grading was tried on September. A forecast made from what was public before that month's tickets came out, graded by the command October will use, missed by {{ rehearsal.202609.clean.model }} on the clean table and {{ rehearsal.202609.first.model }} on the first, the same as the test.
- One test replaces everything after a forecast's cutoff with random numbers and makes sure no forecast changes. Another does that to a route's own fares and makes sure its normal fare doesn't move.
- Six [queries](../sql) work out the main results again in SQL, written separately from the Python. One rebuilds the fares table from the raw tickets. The others start from the Python's tables and take its forecasts and normal fares as given, so they check the sums and not the models. A test runs them on the real tickets and compares {{ sql.compared }} numbers with the registry.
- Every result on this page comes from [RESULTS.md](../RESULTS.md), which the code writes. A test fails if they don't match.
- The government reissues old months. For {{ reissues.months }} months I compared an earlier release with the newest one, and even in the month that changed most, fares moved by an average of {{ reissues.largest }}.

## All the limits

- These are fares people paid, taxes included, without bag or seat fees. Nothing here predicts the price of one flight.
- Only nonstop trips on one airline count: one-way tickets, and half of each round trip. The {{ data.connections_share }} of tickets with a connection or a second airline are left out, so passengers and revenue are lower than a route's totals. Tickets under $15 each way are left out too ({{ data.awards_share }}), since they're probably award travel.
- So are the {{ data.marked_share }} of tickets a field in the file marks, which are mostly very expensive. With them, the average fare on the first table would be {{ data.fare_with_marked }} and not {{ data.fare }}. It matters most on routes with a lot of premium seats: from New York JFK to Los Angeles the mark takes out {{ three.AA.marked }} of American's tickets, averaging {{ three.AA.marked_fare }}, so the dollar gaps on those routes are probably understated. After every cut on this list, {{ clean.kept }} of {{ data.tickets }} tickets are left.
- **Near-zero fares are left out too**, meaning tickets of $15 or more each way where the airline's own part is under $1 and the rest is tax. There were {{ near_zero.tickets }}: {{ near_zero.F9.all }} at Frontier (its flight pass), {{ near_zero.DL.all }} at Delta, {{ near_zero.WN.all }} at Southwest, {{ near_zero.B6.all }} at JetBlue, {{ near_zero.G4.all }} at Allegiant and {{ near_zero.AS.all }} at Alaska. Delta's look like companion tickets, but the file doesn't say.
- Half a round trip isn't priced like a one-way ticket. The extra cost of buying late shows up in both: {{ late.kind.one_way }} for one-way tickets and {{ late.kind.round_trip }} for round trips, leaving out Allegiant.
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
