# Analysis plan

Written on December 28, 2026, before any analysis code. The questions, definitions, thresholds, months and
decision rules below were fixed first. Anything changed later goes in the amendment log at the end, and a
change made after seeing a result is marked that way.

## 1. What the project asks

Since July 2025 U.S. airlines have had to give the government 40% of their tickets every month, and for each
one how far ahead it was bought. This project uses those tickets to ask:

1. **What will next month's fares be?** Can the average fare on each airline, route and booking window be
   called before the government publishes it, and by less error than two simple rules? (Phase 2)
2. **What should a seat on this route cost?** What does a fare look like next to similar routes, and which
   fares sit furthest from that? (Phase 3)
3. **How do people respond to price?** (Phase 4)
4. **What is a pricing rule worth on one flight?** A simulation. (Phase 5)
5. **What happens to fares when an airline comes or goes?** After Spirit stopped flying, did people who buy
   early pay more, or people who buy late? (Phase 6)
6. **How big does a pricing test have to be?** (Phase 7)

**What the data covers.** Tickets on U.S. airlines with every airport in the United States, by month. It has
no fare class, day of travel, time of day, flight number, seats left, or bag and seat fees. Nothing here
predicts the price of one flight.

## 2. What had already been seen

These were known before the plan was written. None of them can be called a finding of this project's tests.

**Late buyers against early buyers, September 2026.** Nonstop one-way fares and half of nonstop round trips
on one airline, fares of $15 and up, airport pairs with at least 50 passengers in both windows, weighted by
passengers.

| Airline | Routes | 22 to 90 days out | 21 days or less | Difference |
|---|---|---|---|---|
| Southwest | 736 | $177 | $315 | +78% |
| JetBlue | 166 | $202 | $326 | +61% |
| Delta | 638 | $258 | $398 | +54% |
| Alaska | 269 | $215 | $327 | +52% |
| United | 581 | $248 | $367 | +48% |
| Frontier | 259 | $91 | $132 | +46% |
| Breeze | 270 | $103 | $151 | +46% |
| American | 760 | $253 | $363 | +43% |
| Allegiant | 327 | $117 | $74 | -36% |

Allegiant's fares ran the other way at every step ($165 at 91 or more days).

**A first try at the forecast.** One airline, one airport pair and one window, with at least 100 passengers in
all four months used (9,018 groups in August and 8,232 in September). Average miss in percent, weighted by
passengers.

| Forecast | August 2026 | September 2026 |
|---|---|---|
| Last year's fare | 20.0% | 22.6% |
| Last year's fare moved by the national change | 12.5% | 13.4% |
| Last month's fare, moved by that route's change a year earlier | 7.7% | 8.9% |
| Last month's fare | 8.2% | 7.4% |
| Last month's fare, moved by that airline and window's change a year earlier | 6.3% | 7.4% |
| Three-number regression fit on August, tested on September | | 7.3% |

Fares in those groups ran about 18% above a year earlier in July and August 2026.

**So August and September 2026 are not untouched test months.** Both had been scored with the simple rules
before this plan existed, and section 7 is written with that in mind.

**Seen while reading the sources, on the day this was written:**

- The monthly price of jet fuel through November 2026, which rose from $2.26 a gallon in February 2026 to
  $3.70 in March and $4.48 in October.
- The two government airfare price indexes through November 2026 (section 3).
- Row counts, column names and the makeup of a few codes in the ticket files. The files hold 193,977,326
  tickets. The first look at them had counted 0.03% to 0.2% fewer in the six months it checked. For September
  2026 the CSV and the Parquet in the same zip agree with each other at 12,037,388, so the files' own counts
  are used.

**Earlier work.** Alexander Luttmann has already used these files to show that late buyers pay more, about
41% more inside 21 days than at 91 or more, with flatter curves at low-cost airlines
([Dynamic Airline Pricing with Transaction Data](https://doi.org/10.2139/ssrn.7166900)). The booking curve
is his finding and not this project's. Donna and Guler studied Spirit's shutdown on 1,427 routes
([paper](https://dx.doi.org/10.2139/ssrn.7191701)). A search on December 28, 2026 turned up no graded forecast
of these fares and no split of the Spirit effect by booking window. That is what a search found and not proof
that none exists.

## 3. Sources and their terms

| Source | What comes from it | Terms | Read |
|---|---|---|---|
| Bureau of Transportation Statistics (BTS), [Origin and Destination Survey, DB1C](https://www.bts.gov/topics/airlines-and-airports/origin-and-destination-survey-data-product), with its [record description](https://www.bts.gov/sites/bts.dot.gov/files/DB1C_Description_for_Bookstore.pdf) dated April 28, 2026 | Tickets | Offered for public download. The page posts no limit on use, and works of the U.S. government carry no copyright (17 U.S.C. 105). BTS is cited as the source. Its website turns away scripts, so the list of file names is read in a browser. The files themselves sit on a public file server that accepts them. | Dec 28, 2026 |
| BTS [T-100 segment data](https://www.transtats.bts.gov/DL_SelectFields.aspx?gnoyr_VQ=GDM&QO_fu146_anzr=Nv4%20Pn44vr45) | Seats, flights and passengers by route and month | Same agency and same footing. The page offers a download form and posts no limit on use. It is asked for one year at a time. | Dec 28, 2026 |
| Energy Information Administration, [Gulf Coast jet fuel spot price](https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?n=PET&s=EER_EPJK_PF4_RGC_DPG&f=M), monthly | Fuel cost | [Public domain](https://www.eia.gov/about/copyrights_reuse.php), with credit and the date asked for. EIA names Thomson Reuters as the origin of this series. Its site turns away scripts, so the monthly averages were read in a browser. | Dec 28, 2026 |
| Bureau of Labor Statistics (BLS), consumer price index for airline fares (CUUR0000SETG01) and producer price index for domestic scheduled passenger air transportation (PCU4811114811111), through its public API | National airfare price changes | [Public domain](https://www.bls.gov/bls/linksite.htm), with BLS cited. | Dec 28, 2026 |

**Not used.** The older DB1B survey ended in June 2025. It is a 10% sample by quarter with no booking window,
so it is background only and is never joined to the new data. FRED's terms limit storing its data, so the
price indexes come from BLS.

**When each thing is public.** This decides what a forecast may use. Here month M is the month being forecast.

| | Public |
|---|---|
| Tickets for M | About the 15th of the third month after M. September 2026 came out on December 15, 2026. |
| Tickets for M-1 | About a month before that |
| T-100 for M-1 | A few days before the tickets for M-1. September 2026 was added on December 10, 2026. |
| Consumer and producer price indexes for M and M+1 | About the 15th of the month after each |
| Jet fuel for M and M+1 | Within days of the end of each month |

## 4. Definitions

- **Month.** The month the first flight on the ticket was flown (`RpYear`, `RpMonth`). BTS tells airlines to
  file a ticket under that month. A return flight can fall in the next month.
- **Airline.** The airline that sold the flight (`MktCarrier`), which is the name on the ticket. A regional
  partner's flight belongs to the airline that sold it. Hawaiian's tickets were filed under Alaska's code from
  January 2026 on, so the two are one airline here in every month.
- **Route.** Two airports, in either direction. New York's airports are three different places.
- **Booking window.** How long before travel the ticket was bought, in the file's three groups: up to 21 days
  (`21AP`), 22 to 90 days (`2290`), 91 days or more (`91UP`). Any other code is counted, reported and left out.
- **Fare.** What one person paid for one direction, taxes included, bag and seat fees not included.
  - A one-way ticket with one flight counts at its full price.
  - A round trip with one flight each way on one airline counts at half its price. It is one passenger.
- **Nonstop.** A flight with no stop listed on its coupon (`ViaApt` is blank).
- **A group** is one airline, one route and one booking window. It is what gets forecast.
- **Average fare.** The plain average over tickets in a group. The file is one passenger to a row.
- **Passengers** are passengers in the sample. Multiply by 2.5 for an estimate of all of them.

## 5. What is left out, and counted

- Tickets with a connection, more than one airline, or more than two flights. They are not part of a nonstop
  fare. Their share is reported.
- **Award tickets and the like.** Fares under $15 each way, and tickets where the tax is the whole price.
- **Very expensive tickets the file marks.** `DollarCred` is 0 on 0.3% to 0.8% of tickets. The record
  description calls the field "currently not used", but the zeros sit on tickets with a median near $1,000 or
  more. They are left out, as is usual with the older survey, and the average with them put back is reported.
- Tickets with no amount.
- No average is shown for a group with fewer than 50 tickets.

## 6. Releases

BTS reissues old months. July 2025 is on its fifteenth release.

- Every download is recorded in `releases/` with its release number, date, size and SHA-256.
- When a month is reissued, its table is built again and the old one is kept.
- **A forecast is graded against the first release of its month,** and that grade never changes. Later
  releases are graded too, in a separate column.
- **The test in section 7 uses the releases public on December 28, 2026.** Most months had been reissued by
  then, so the test sees cleaner data than a forecaster had at the time. The survey's first public release was
  on February 17, 2026, and early months came out in batches. The test follows the schedule as it runs now:
  one month at a time, with the month before already out. This is a limit of the test, and the live forecasts
  do not have it.

## 7. Question 1: next month's fares

**What gets a forecast.** Every group with at least 100 passengers in the last public month, M-1.

**What gets graded.** Those with at least 50 passengers in month M. The rest are counted. This cannot be known
in advance, so the forecast is made for all of them.

**The score.** The average miss in percent, `|forecast - actual| / actual`, weighted by passengers in month M.
Also reported: the average miss in dollars, the share of groups within 10%, and the average signed miss.

**The two simple rules to beat**

1. **Last month.** The same group's fare in M-1.
2. **Last month, moved.** That fare, moved by the change its airline and window made from M-1 to M a year
   earlier. The change is a passenger-weighted average over the groups present in both of those months.

The tickets start in July 2025, so **the second rule exists only for August and September 2026** in this test.
From January to July 2026 there is no year-earlier change to use.

**Months**

- **Building:** forecasts for August to December 2025. Every choice about inputs and settings is made on
  these, and nothing later is scored while choices are being made.
- **Testing:** forecasts for January to September 2026, nine months, one step ahead. Each uses models fit on
  the months before it. The test is run after the choices are frozen in a commit.

**What is tried**

| | |
|---|---|
| Steady | Last month's fare with sampling noise taken out, by pulling it toward the group's own recent fares |
| Regression | The change from last month, from a short list of inputs, with each weight held near a starting value fixed in advance |
| Trees | Gradient boosting on the route's own part of the change |
| Blend | The average of the regression and the trees |

One of these is named **the model** when the choices are frozen, from its score on the building months. All of
them are shown.

**Inputs.** Only what was public the day before month M's tickets came out:

- fares and passenger counts through M-1, for the group, its airline, its route and its rivals there
- the change a year earlier, where the tickets go back that far, at four levels: nation, airline and window,
  route, group. Each level is pulled toward the one above by how little data it has.
- T-100 seats, flights and passengers through M-1, including how full the route ran in month M of earlier
  years
- jet fuel and the two price indexes through M+1
- distance

**No look-ahead.** The code that builds inputs takes a cutoff and never sees rows past it. A test replaces
everything after the cutoff with random numbers and checks that no input changes.

**The decision rule, fixed in advance.** The model adds something only if both of these hold:

1. Over January to September 2026 together, its miss is smaller than last month's fare gives.
2. Over the months where the second rule exists, its miss is smaller than that rule gives.

"Smaller" means that the 95% interval of the difference leaves out zero, from 2,000 redraws in which an
airline's month is drawn whole or not at all. One number is reported beside these as a check: the comparison
with the second rule over all nine months, with last month's fare standing in where there is no year-earlier
change.

If the model fails either part, the published forecast is the simple rule with the smaller miss over the
months where both exist, and the site says so. The model's own forecast is still saved next to it.

**August and September were seen first.** The simple rules' scores there were known before the plan. The
model's were not, but the idea that an airline-wide change a year earlier helps came partly from them. The
first clean test is October 2026.

**The range.** Each forecast has a range meant to hold the fare 80% of the time. It comes from how far the same
method missed in earlier test months, on groups with similar booking windows and passenger counts. How often
past ranges held is reported.

**How much of the miss nobody can avoid.** The published average is itself a sample. From the spread of fares
inside each group, the project works out the miss that a perfect forecast would still have, and reports it
beside the scores.

**The saved forecast.** October 2026, made from what is public on the day it is saved. It carries its date, the
releases it used and a SHA-256, and it is never edited.

## 8. Question 2: what should this seat cost?

- A model predicts the fare for an airline, route and window from distance, month, the number of airlines on
  the route, seats, airport size, and how much of the route is vacation travel. The airline's own past fares on
  that route are left out, because the question is what similar routes cost.
- Every fare is predicted by a model that was fit without that route.
- **The review list.** For each airline, the 25 routes furthest from the prediction with at least 200
  passengers, with the passengers and dollars involved. It is called "worth a look". A fare can be far from
  similar routes for good reasons, and the page says so.
- **Allegiant.** Why its late fares are lower is looked into before anything about it is published. The things
  to check: whether early tickets hold bundles or fees, whether the mix of routes differs by window, whether
  the pattern holds route by route and month by month, and whether taxes show how the fare was filed.

## 9. Question 3: how people respond to price

- The estimate is the percent change in passengers for a 1% change in fare, by window, on changes from month to
  month within a route.
- Prices and demand push on each other, so a plain regression is reported only as a comparison. The instruments
  are fuel cost times distance, and rivals' seats.
- **Weak instruments.** If the first-stage F statistic is under 10, or the 95% interval is wider than the
  published range it is compared with, the estimate is reported and not used. Later phases then use a published
  range, with its source.

## 10. Question 4: the pricing simulator

- One flight sells out over time to early buyers, who care more about price, and late buyers, who care less.
- Three rules are compared on the same random buyers: one fixed fare, a ladder that rises as the date nears, and
  a rule that sets the fare from the seats left.
- It is a simulation, it is labeled as one everywhere, and its assumptions are listed next to its results. The
  code is checked against a small case that can be worked out by hand.

## 11. Question 5: when a rival comes or goes

- An airline is on a route if it carries at least 100 sampled passengers there in a month. An entry or exit
  counts when it holds for three months on both sides.
- Routes that changed are compared with routes that did not change in the same months, with a method that allows
  different start dates. The months before the change are shown.
- **Spirit** stopped flying on May 2, 2026. April and May are left out as a gap. The result is reported by booking
  window. Early buyers who flew in summer may have bought before the shutdown, so the windows are read with the
  purchase date in mind.
- "Early buyers paid more" or "late buyers paid more" is said only if the 95% interval of the difference between
  windows leaves out zero.

## 12. Question 6: the experiment planner

- It answers how many routes and weeks a price test needs, for a plain split by route and for a switchback that
  turns the change on and off by week.
- It starts from the month-to-month noise in these fares. The files are monthly, so weekly noise is an
  assumption, and the tool says which one.

## 13. Reporting

- Every number on the site, in the README and in the workbook comes from the registry the code writes to
  `RESULTS.md`.
- A null is reported as plainly as a win.
- Wording about airlines stays neutral.
- The home page says these are fares people paid, taxes included, without bag or seat fees.

Details that sections 8 to 12 leave open are added to the log below before their results are worked out.

## Amendment log

| # | Date | What changed | Why | Result seen first? |
|---|---|---|---|---|
| 1 | Dec 28, 2026 | Notes that the first look measured its misses in logs, which is why its numbers differ a little from this plan's score. With this plan's score and the same groups, last month's fare misses by 8.8% in August and 7.3% in September, and the moved fare by 6.4% and 7.3%. | Found while checking that this project's table gives the first look's results. The groups match within 23 of 8,232. | Yes, for the simple rules in those two months, which section 2 already lists. No model had been scored. |
| 2 | Dec 28, 2026 | Writes out the second simple rule: the average change in log fare over groups with at least 100 passengers in both year-earlier months, weighted by passengers in the later one. | The plan's sentence left the formula open. This is the one that gives the first look's numbers. | Yes, for the simple rules in August and September. |
| 3 | Dec 28, 2026 | The forecast is built in two parts: the airline's move in that window, and the route's own. The airline's move uses the change a year earlier where it exists and the two price indexes. Four weights that a few months of data cannot settle start at fixed values (0.5 on the producer index, 0.5 on when tickets were bought, 0.7 on how an airline differed from the nation a year earlier, 0.3 on what a route did a year earlier that the model cannot explain) and move as months come in. (Amendment 30 corrects part of this.) | Needed to write the code. The producer index is built from average revenue per passenger on flights in the month, which is close to what is being forecast. | Building months only. The values were set by reasoning and not tuned. |
| 4 | Dec 28, 2026 | The regression and the trees use ten inputs and leave the other sixteen out. The ten: how traffic, seats and how full the planes were moved at this time in the last three years, for the route and for its two airports; the fare next to the airline's other windows on the route; the group's own last two moves and its gap from its recent level; and changes in its passengers and in its share of one-way tickets. | These kept the same sign in most of the building months. The others changed sign from month to month. | Building months only. |
| 5 | Dec 28, 2026 | **The regression is named the model.** Over forecasts for September to December 2025 the average miss was 8.82% for the regression, 8.92% for the trees, 8.84% for the blend, 9.18% for the steady level and 9.19% for last month's fare. | Best score on the building months, as the plan says. It did worse than last month's fare in one of the four, November 2025. | Building months only. No forecast for January 2026 or later had been made. |
| 6 | Dec 28, 2026 | A range is the forecast times and divided by the same factor, taken from earlier misses on groups in the same window and of similar size. The building months count as earlier months, so that January 2026 has something to go on. | The plan left the exact form open. | No range had been scored. |
| 7 | Dec 28, 2026 | Jet fuel is not an input to any of the models. It is still read and stored. | Five building months are too few to fit a weight on it. What fuel does to fares in a month shows up in the two price indexes, which are used. The code had been this way since the choices were frozen, and only this note came after the test. | Yes, for this note. The choice itself was made on the building months. |
| 8 | Dec 28, 2026 | Adds a check that was not planned: the same test with the two price indexes taken out. The miss is 9.03% over the nine months and 6.65% over August and September, and it still beats both simple rules. The published method does not change. | The producer index is close to what is being forecast, so it was worth knowing how much of the result rests on it. | Yes. The test had been run. |
| 9 | Dec 28, 2026 | Adds a check on reissued files. An archived copy of the survey's page from May 2026 names earlier releases of July to December 2025, and the server still has them. Their average fares are within 0.06% of the newest releases on average in every one of the six months. The survey's first releases, from February 2026, were not found. | Section 6 says the test sees cleaner data than a forecaster had. This measures how much cleaner. | Yes. The test had been run. |
| 10 | Dec 28, 2026 | A saved forecast also holds the steady level, the trees and the blend, in columns marked "other". They are graded and shown, and the published forecast stays the regression. | The blend scored slightly better than the regression on the test months. Naming it now would be choosing after the fact, so it is saved and graded from here on. | Yes. The test had been run. |
| 11 | Dec 28, 2026 | From question 2 on, tickets where the airline's own part of the price is under $1 each way are left out too. | They are flight passes and not fares. Frontier's [GoWild pass](https://www.flyfrontier.com/deals/gowild-pass/) books each flight at $0.01 plus taxes, which is over the $15 line in section 5. Found while looking into Allegiant. They are 6% of Frontier's tickets and 20% of its late ones in September 2026. The October 2026 forecast was saved with them in, is graded with them in, and is not changed. | Yes, for question 1. No fare had been compared with its normal. |
| 12 | Dec 28, 2026 | From question 2 on, Palm Beach has one code, `DJT`, in every month. | Its code changed from `PBI` in July and August 2026, and the tickets switch in August. The first version of the table reads that as one airport closing and another opening. | Yes, for question 1. |
| 13 | Dec 28, 2026 | Settles what section 8 left open. **Months:** every month is used to fit, and the review list covers July to September 2026. **Routes:** the routes are split at random into ten sets, and each set is predicted by a model fit on the other nine, all airlines on a route together. **Inputs:** airline, window, month, distance, airlines on the route and between the two metro areas, whether a low-cost rival flies it, seats, flights and seats per flight, the size of both airports, the airline's share of passengers at each, and two measures of vacation travel at each airport that leave the route itself out: the share of round trips that are visitors, and the share of tickets bought more than 21 days ahead. A rival's fare is not an input. **What is tried:** a regression and gradient boosting. The one with the smaller miss on July to December 2025 is used. **The rule:** it adds something only if its miss on January to September 2026 is smaller than that of a plain curve of fare against distance, fit for each airline, window and month, with a 95% interval from 2,000 redraws of whole routes. If not, the curve is used. | Needed before the code is run. The airline's share at each airport is an addition: the plan's list did not have it, and airlines are known to charge more where they are big. | No. |
| 14 | Dec 28, 2026 | How a route gets on the review list. A route's gap is what its passengers paid over July to September 2026 divided by what they would have paid at the normal fares, over all three windows. It needs 200 sampled passengers. The list has the 25 with the largest gap in either direction, in logs, for each airline with at least 50 such routes. Each row also has the gap by window, the passengers and dollars (times 2.5), and the gap in the same months of 2025. | The plan did not say how windows and months are put together. A gap that was there a year ago is more likely to be something the model cannot see. | No. |
| 15 | Dec 28, 2026 | **Gradient boosting is the method for question 2.** On July to December 2025, for routes the models had not seen, its average miss was 11.4%, against 13.5% for the regression and 16.1% for the plain curve. Distances the file leaves out (Palm Beach in July 2026) are filled in from the same route in other months. | The rule in amendment 13. | 2025 months only. No month of 2026 had been scored for question 2. |
| 16 | Dec 28, 2026 | Adds a check that was not planned: the question 1 test on the clean table of amendments 11 and 12. The model misses by 8.85% and last month's fare by 9.69% over the nine months, and 6.59% against 7.01% for the moved fare in August and September, so it still passes both parts. The October forecast made this way is 14% higher on average for Frontier (late fares of $158 against $131), about 5% different on Palm Beach routes, and within about 1% on average at every other airline. | To see how much the flight passes and the renamed airport matter to a forecast that was already saved. The saved one is not changed. | Yes. The test had been run. |
| 17 | Dec 28, 2026 | Adds three checks on Allegiant that section 8 did not list: one-way tickets and round trips apart, the gap by how full the route's planes were, and whether its booking windows could be filed backwards. The last uses a route that went on sale on November 18, 2025 and first flew on February 6, 2026, 80 days later. | Its late buyers hold more round trips than its early ones, which is also the reverse of other airlines, so a filing mistake had to be ruled out. | Yes. Allegiant's pattern was known before the plan. |
| 18 | Dec 28, 2026 | **The main forecast for October 2026 is a second one, made from the clean table, and it is graded on the clean table.** The first one, saved earlier the same day, is kept, marked superseded, and graded on the table it was made from. Both grades are shown. The method, its settings and the decision rule are the same. From November 2026 on there is one forecast a month, from the clean table. | The first table counts Frontier's flight passes as fares and splits Palm Beach in two. Both were found after the first forecast was saved and before any October number was out. | Yes, for the test: it had been run on both tables. No October number was out. |
| 19 | Dec 28, 2026 | The rule in amendment 11 is called "near-zero fares" and covers every ticket of $15 or more each way where the airline's own part is under $1 each way, including those where it is exactly nothing. Those last ones were already left out of the first table ("tax is the whole price" in section 5), so the fares do not change. | The rule is not only about Frontier's pass. Of 958,840 tickets it leaves out, 570,143 are Frontier's, 274,552 are Delta's, 46,596 Southwest's, 23,695 JetBlue's, 22,825 Allegiant's and 10,205 Alaska's. Delta's are nearly all round trips that paid every flat tax ($30.80 on most). Its award tickets show up at $11.20, so these look more like companion tickets than awards. The file does not say which. | Yes. |
| 20 | Dec 28, 2026 | Adds a second view of the review list: the 100 routes furthest from normal in dollars, over every airline. | The first list ranks by percentage, and only 16 of those 100 are on it. | Yes. |
| 21 | Dec 28, 2026 | How a saved forecast is graded: from the numbers in its own file, to the cent, against the first release of its month, on groups with at least 50 passengers. Forecasts for groups with fewer, or none, are counted. The grade is written once, and a later release is graded next to it. The command was tried on September 2026 with a forecast made from what was public before it, and gave the test's own scores for that month on both tables (6.79% and 6.81%). | So that October can be graded the day it comes out. | Yes, for September. |
| 22 | Dec 28, 2026 | Saved forecasts are timestamped with [OpenTimestamps](https://opentimestamps.org/), which puts a fingerprint of the file in the Bitcoin blockchain. The proofs are kept next to the forecasts. | The project stays private until every part is finished, so the date a forecast was made needs proof that does not depend on when it was published. | No. |
| 23 | Dec 28, 2026 | **Question 3, details fixed before any estimate was run.** Clean table. A row is one airline, route and window in two months in a row, with at least 100 passengers in both. It holds the change in log passengers and the change in log fare. Each airline's month gets its own level, so only differences between an airline's routes count. **Fuel instrument:** the change in the jet fuel price in dollars a gallon, times the route's distance, using prices from when the tickets were bought: the average of the travel month and the one before for 0 to 21 days, of one to three months before for 22 to 90, and of three to six months before for 91 or more. **Rivals' seats instrument:** the change in other airlines' seats on the route, as a share of all its seats. Seats on small jets are given to the airline that sold the tickets, by each one's share of the passengers in the ticket file. Rivals' seats can take passengers away directly, whatever the fare does, so an estimate from them alone is shown and never used. **Errors** allow for shared shocks within a route and within a month, with 13 degrees of freedom, because there are only 14 changes from month to month. **An extra test that can sink the estimate:** the same instrument is lined up with passenger changes in the same months one and two years earlier, from the flight counts, when fuel did not move this way. If it predicts those, it is picking up seasons, and the estimate is not used. **Published ranges it is compared with,** from Gillen, Morrison and Stewart as reproduced in the [IATA report](https://www.iata.org/en/iata-repository/publications/economic-reports/estimating-air-travel-demand-elasticities---by-intervistas) (page 8): business travel -0.60 to -1.43 for tickets bought late, leisure travel -0.79 to -1.74 for the other two windows, each over short and long domestic trips. | Section 9 left these open. | No. |
| 24 | Dec 28, 2026 | **Question 3 has no usable estimate, and later parts use published ranges.** The fuel instrument is weak in all three windows (F of 3.2, 0.1 and 0.04, and the plan asks for 10). Two checks were added after seeing that: changes from a year earlier in place of the month before, for July to September, and fuel as a share of the route's 2025 fare. Neither gives an estimate narrow enough to use in any window. The base case takes the middle of the published medians for short and long domestic trips, -0.9 for business and -1.3 for leisure. The low and high cases take the ends of the ranges in amendment 23. | Section 9 says what to do when the instruments are weak. Fuel nearly doubled in early 2026, but an airline's fares on long routes did not rise more than on its short ones, so it moved fares in a way this method cannot use. | Yes. |
| 25 | Dec 28, 2026 | **Question 4, details fixed before the simulation was run.** One flight with 128 seats, the average domestic flight in the flight counts, on sale for 150 days. Early buyers come 150 to 22 days ahead, in the two windows the tickets use, and late buyers in the last 21 days. Shoppers arrive at random (Poisson), evenly over each window. The share who buy at a fare p is exp(-e(p / r - 1)) of the number who would buy at r, where r is the average fare paid in that window over the last twelve months and e is the sensitivity from amendment 24, so e is the elasticity at today's average fare. The number of shoppers is set so that at those average fares the flight fills as full as the average flight does. A flight is slow (70% of the usual demand), normal or busy (130%), with odds of 1 in 4, 1 in 2 and 1 in 4, and no rule is told which. Rules: the best single fare; the best ladder of three fares that never fall as the date nears; and a fare set each morning from the days and seats left, by dynamic programming that knows only the average demand. Fares move in $10 steps from $50 to $900. All three see the same shoppers. No overbooking, no-shows, connecting passengers, rivals, or cost of carrying one more person. | Section 10 left these open. | No. |
| 26 | Dec 28, 2026 | **Question 5, details fixed before any fare was compared.** (I had counted entries and exits by month, not looked at fares.) The outcome is the log average fare of the other airlines on the route, one row for each airline and window, with at least 50 passengers in every month used. **Entries and exits in general:** October 2025 to July 2026, at other airlines than Spirit, on routes Spirit never flew in these files. Each is compared with the same months at routes whose airlines did not change from three months before to two months after, leaving out routes between the same two cities as a route that changed. For the comparison routes, the change in fare is fit on airline, distance, how much of each end's traffic is visitors, and passengers. The effect is what the changed routes did beyond that fit, weighted by passengers before the change. Headline: months 0 to 2 against months -3 to -1. An entry by an airline that also flew the route in the same months a year earlier counts as seasonal, and is shown apart from new ones. **Spirit:** routes with at least 100 sampled Spirit passengers in each month of July to September 2025 and of January to March 2026. July, August and September 2026 are each compared with the same month of 2025, so the season is the same. The comparison routes never had Spirit, are not between two cities Spirit linked, and kept the same airlines. Same fit. **Did they move together before?** For entries and exits, months -6 to -4 against -3 to -1. For Spirit, October 2025 to March 2026 against July to September 2025. If the 95% interval of either leaves out zero, the result is shown as a difference and not as an effect. **Early or late?** Late is 0 to 21 days and early is the other two windows together. Early tickets for July and August were mostly bought before the shutdown, so September is also shown alone. Intervals come from 500 redraws of whole routes. **Also shown:** the average fare on the route with Spirit's own tickets counted, the tenth-percentile fare, and passengers. | Section 11 left these open. | No. |
| 27 | Dec 28, 2026 | An exit counts as seasonal if the airline was also gone from the route in the same months a year earlier, and as lasting if it was there. Amendment 26 only defined this for entries, and the first run used the entry rule for both. The figures for all exits together do not change. | The entry rule read backwards for exits. | Yes. |
| 28 | Dec 28, 2026 | **Question 6, details fixed before the noise was measured.** What is tested: passengers, average fare or revenue on a route, each as a log. Noise is measured for each airline from its own routes, on those with at least 100 sampled passengers in every month compared, as the spread of the change over 1 to 6 months after taking out the airline's average change. The share of it that comes from the file being a 40% sample is taken off, because an airline sees all its tickets. **From months to weeks, which is an assumption:** the noise is a part that comes and goes and a part that drifts (a random walk), fit to the spreads at 1 to 6 months. The part that comes and goes is taken to carry over by half from one week to the next. The tool also shows none and 80%. **Plain split:** half the routes get the change, and each route is compared with as many weeks before it. **Switchback:** every route turns the change on and off by week, half of them starting with it on. It assumes that one week's price does not move the next week's sales. A test is long enough when it would find a change of the stated size 80% of the time, at the 5% level. **The example:** a $5 higher price for everyone, as with a bag fee everyone pays. The drop in passengers it should cause comes from amendment 24's three cases. | Section 12 left these open. | No. |
| 29 | Dec 28, 2026 | **The monthly job.** Every day it asks the server for each name the next month's file could have (release 1 to 4, dated in the last 12 days), because the server does not list its files. When one is there it fetches the Parquet, builds the tables and grades the saved forecast. It then saves the forecast for the month after with the same method and settings, once T-100 has the month just released and both price indexes have the month being forecast, and only if that month's own tickets are not out. The ranges use every graded month so far. The new forecast is committed, then timestamped. A reissued older month is not looked for. It has to be fetched by name. The test, the review list, the rival comparisons, the simulator and the planner stay as they are, on July 2025 to September 2026. **The site** shows only numbers from the registry and the files in `results/`. | Sections 7 and 13 left the details open. | No. |
| 30 | Dec 28, 2026 | **Corrects amendment 3 and adds three checks on the test.** Amendment 3 says its four weights rest on the building months only. That's wrong for two of them, the 0.7 and the 0.3. They only matter when a year-earlier month exists, which first happens in August 2026, so no building month could inform them, and I had already seen how the simple rules did in August and September (amendment 1). Three checks were added: other values for those two weights, the lead over each rule with a month as one observation, and how far off the average over all tickets was each month. The model's win over the moved fare is now described as unsettled. The lead over last month's fare holds with nine months as nine observations. The method, the decision rule and the saved forecasts don't change. | A reviewer who hadn't seen the work reran the test with other weights and found that some of them lose to the moved fare. | Yes. The test had been run. |
| 31 | Dec 28, 2026 | The simulation also shows today's average fares, charged in each window, and compares every rule with them. The response to price page shows every instrument tried, where it had only shown fuel alone. The planner shows the share of passengers lost as 1 - exp(-x), where it had shown x, which could pass 100%. The routes it says are needed don't change. | One fare for everyone is a weak thing to compare with, because no airline sells that way. | Yes. |
| 32 | Dec 28, 2026 | The comparison of booking windows on the same route is given as a range over four weightings: by the passengers in each window, and by all of them. It had been weighted only by people who bought 91 days or more ahead, which gives the lowest answer. | The answer depends on the weights and the page didn't say so. | Yes. |
| 33 | Dec 28, 2026 | The pages now give the result for every entry together next to the one for new entries, say that whether late buyers were hit harder after Spirit left can't be told, and mark the numbers with Spirit's own tickets counted where the routes were already moving differently. Section 2 says Donna and Guler studied Spirit's shutdown. Their data ends in 2025, so they studied the routes it left before that. | The reviewer found the first three. I found the last while checking the reviewer's note on that paper. | Yes. |
| 34 | Dec 28, 2026 | **Three routes worked through, and the main questions asked again in SQL.** I picked the three routes from the review after seeing it: Delta from Atlanta to Detroit, American from New York JFK to Los Angeles and Breeze from Orlando to Raleigh-Durham. The page adds no model. It shows the clean fares, the normal fares already on record and the T-100 flight counts for July to September of both years, and an average needs 50 tickets like everywhere else. A small jet's flights count for the airline that sold most of its tickets that month. The reasons it gives are readings of those numbers, and none of them is tested. A review of the first draft found that its main reason for Delta, filling new seats, didn't fit the months. Looking again turned up a fare of about $59 that Delta sold mostly from Atlanta, so the page counts the routes where it was 10% or more of early tickets and which of them Frontier flew. I set the $58 to $60 range and the 10% line after seeing the fares. It also splits Delta's connecting tickets by miles, for a rough price of the same flight. Six queries in `sql/` work out the main results a second way, and a test compares them with the registry. The review opens on dollars, with percent second. No earlier number changes. | To show what I'd do with the review list, and to have the main numbers checked by separate code. | Yes. |
| 35 | Dec 29, 2026 | **The repository is public.** It opened at 06:14 UTC on December 29, 2026. A search that day found no October 2026 ticket file, so the October forecast was public before the release. | So anyone can check the forecast against the release. | No. |
