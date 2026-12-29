# Results

Every number cited in the README, with the function that made it. This file is written by `python -m fares results`. Do not edit it by hand.
The exact values are in [results/results.json](results/results.json) under the same keys.

## airline

| Key | Shown as | Made by | Note |
|---|---|---|---|
| `airline.AA.last_month` | 7.2% | `report.register_test` |  |
| `airline.AA.model` | 6.9% | `report.register_test` | 15,042 groups |
| `airline.AS.last_month` | 8.9% | `report.register_test` |  |
| `airline.AS.model` | 7.8% | `report.register_test` | 6,493 groups |
| `airline.B6.last_month` | 10.4% | `report.register_test` |  |
| `airline.B6.model` | 9.7% | `report.register_test` | 3,838 groups |
| `airline.DL.last_month` | 7.8% | `report.register_test` |  |
| `airline.DL.model` | 7.2% | `report.register_test` | 13,694 groups |
| `airline.F9.last_month` | 15.8% | `report.register_test` |  |
| `airline.F9.model` | 14.9% | `report.register_test` | 5,540 groups |
| `airline.G4.last_month` | 22.1% | `report.register_test` |  |
| `airline.G4.model` | 19.9% | `report.register_test` | 7,570 groups |
| `airline.MX.last_month` | 14.9% | `report.register_test` |  |
| `airline.MX.model` | 12.9% | `report.register_test` | 4,559 groups |
| `airline.NK.last_month` | 17.1% | `report.register_test` |  |
| `airline.NK.model` | 16.4% | `report.register_test` | 1,305 groups |
| `airline.SY.last_month` | 12.5% | `report.register_test` |  |
| `airline.SY.model` | 11.3% | `report.register_test` | 906 groups |
| `airline.UA.last_month` | 7.7% | `report.register_test` |  |
| `airline.UA.model` | 7.2% | `report.register_test` | 11,904 groups |
| `airline.WN.last_month` | 8.2% | `report.register_test` |  |
| `airline.WN.model` | 7.1% | `report.register_test` | 16,508 groups |
| `airline.XP.last_month` | 16.7% | `report.register_test` |  |
| `airline.XP.model` | 13.6% | `report.register_test` | 1,016 groups |

## allegiant

| Key | Shown as | Made by | Note |
|---|---|---|---|
| `allegiant.202507.gap` | -30% | `windows.gap` |  |
| `allegiant.202508.gap` | -35% | `windows.gap` |  |
| `allegiant.202509.gap` | -30% | `windows.gap` |  |
| `allegiant.202510.gap` | -27% | `windows.gap` |  |
| `allegiant.202511.gap` | -5% | `windows.gap` |  |
| `allegiant.202512.gap` | -4% | `windows.gap` |  |
| `allegiant.202601.gap` | -29% | `windows.gap` |  |
| `allegiant.202602.gap` | -23% | `windows.gap` |  |
| `allegiant.202603.gap` | -11% | `windows.gap` |  |
| `allegiant.202604.gap` | -8% | `windows.gap` |  |
| `allegiant.202605.gap` | -22% | `windows.gap` |  |
| `allegiant.202606.gap` | -25% | `windows.gap` |  |
| `allegiant.202607.gap` | -33% | `windows.gap` |  |
| `allegiant.202608.gap` | -39% | `windows.gap` |  |
| `allegiant.202609.gap` | -36% | `windows.gap` |  |
| `allegiant.flat_tax.21AP` | $15.30 | `windows.flat_tax` | each way, middle of 3,559,013 tickets |
| `allegiant.flat_tax.2290` | $15.30 | `windows.flat_tax` | each way, middle of 1,640,140 tickets |
| `allegiant.flat_tax.91UP` | $15.40 | `windows.flat_tax` | each way, middle of 330,086 tickets |
| `allegiant.full.0` | -14% | `windows.by_how_full` | 0% to 70% of seats filled, 507 routes and months |
| `allegiant.full.70` | -14% | `windows.by_how_full` | 70% to 80% of seats filled, 1,240 routes and months |
| `allegiant.full.80` | -21% | `windows.by_how_full` | 80% to 90% of seats filled, 3,205 routes and months |
| `allegiant.full.90` | -31% | `windows.by_how_full` | 90% to 100% of seats filled, 1,323 routes and months |
| `allegiant.new_route.early` | 3% | `windows.mix` |  |
| `allegiant.new_route.late` | 69% | `windows.mix` | La Crosse to Mesa, February 2026. On sale 80 days before its first flight |
| `allegiant.one_way.gap` | -24% | `windows.gap` |  |
| `allegiant.round_trip.gap` | -21% | `windows.gap` |  |

## clean

| Key | Shown as | Made by | Note |
|---|---|---|---|
| `clean.kept` | 123,834,221 | `report.register_passes` | tickets in the clean table |

## data

| Key | Shown as | Made by | Note |
|---|---|---|---|
| `data.awards` | 13,041,887 | `report.register_data` | under $15 each way |
| `data.awards_share` | 6.7% | `report.register_data` | under $15 each way |
| `data.connections` | 54,833,730 | `report.register_data` | more than a one-way or a round trip on one airline |
| `data.connections_share` | 28.3% | `report.register_data` | more than a one-way or a round trip on one airline |
| `data.fare` | $237 | `report.register_data` | average fare each way over the tickets kept |
| `data.fare_with_marked` | $242 | `report.register_data` | the same with the marked expensive tickets put back |
| `data.kept` | 124,437,344 | `report.register_data` | kept |
| `data.kept_share` | 64.2% | `report.register_data` | kept |
| `data.marked` | 762,478 | `report.register_data` | marked in DollarCred |
| `data.marked_share` | 0.4% | `report.register_data` | marked in DollarCred |
| `data.months` | 15 | `report.register_data` | July 2025 to September 2026 |
| `data.no_amount` | 8,559 | `report.register_data` | no amount |
| `data.no_amount_share` | 0.004% | `report.register_data` | no amount |
| `data.stops` | 533,097 | `report.register_data` | a stop on the way |
| `data.stops_share` | 0.3% | `report.register_data` | a stop on the way |
| `data.tax_only` | 355,716 | `report.register_data` | tax is the whole price |
| `data.tax_only_share` | 0.2% | `report.register_data` | tax is the whole price |
| `data.tickets` | 193,977,326 | `report.register_data` | tickets in the newest release of each month |
| `data.tickets_millions` | 194 million | `report.register_data` |  |
| `data.unknown_window` | 4,515 | `report.register_data` | an unknown booking window |
| `data.unknown_window_share` | 0.002% | `report.register_data` | an unknown booking window |

## decision

| Key | Shown as | Made by | Note |
|---|---|---|---|
| `decision.adds` | yes | `grade.decide` | whether the model beat both simple rules |
| `decision.check.airline_months` | 250 | `grade.decide` |  |
| `decision.check.gap` | 0.59 points | `grade.decide` | how much smaller the model's miss is |
| `decision.check.interval` | 0.41 to 0.78 points | `grade.decide` | 95% interval over 250 airline-months |
| `decision.last_month.airline_months` | 250 | `grade.decide` |  |
| `decision.last_month.gap` | 0.84 points | `grade.decide` | how much smaller the model's miss is |
| `decision.last_month.interval` | 0.57 to 1.14 points | `grade.decide` | 95% interval over 250 airline-months |
| `decision.months_won` | 8 of 9 | `report.register_test` | test months where the model's miss was smaller than last month's fare gave |
| `decision.moved.airline_months` | 59 | `grade.decide` |  |
| `decision.moved.gap` | 0.44 points | `grade.decide` | how much smaller the model's miss is |
| `decision.moved.interval` | 0.17 to 0.73 points | `grade.decide` | 95% interval over 59 airline-months |

## forecast

| Key | Shown as | Made by | Note |
|---|---|---|---|
| `forecast.202610.airlines` | 27 | `saved.write` |  |
| `forecast.202610.all.change` | +3.6% | `saved.write` |  |
| `forecast.202610.all.fare` | $272 | `saved.write` | weighted by last month's passengers |
| `forecast.202610.all.last_month` | $262 | `saved.write` | weighted by last month's passengers |
| `forecast.202610.early.change` | +1.3% | `saved.write` |  |
| `forecast.202610.early.fare` | $236 | `saved.write` | weighted by last month's passengers |
| `forecast.202610.early.last_month` | $233 | `saved.write` | weighted by last month's passengers |
| `forecast.202610.groups` | 9,712 | `saved.write` | one airline, one route, one booking window |
| `forecast.202610.late.change` | +3.0% | `saved.write` |  |
| `forecast.202610.late.fare` | $320 | `saved.write` | weighted by last month's passengers |
| `forecast.202610.late.last_month` | $310 | `saved.write` | weighted by last month's passengers |
| `forecast.202610.method` | regression | `saved.write` |  |
| `forecast.202610.middle.change` | +5.0% | `saved.write` |  |
| `forecast.202610.middle.fare` | $225 | `saved.write` | weighted by last month's passengers |
| `forecast.202610.middle.last_month` | $215 | `saved.write` | weighted by last month's passengers |
| `forecast.202610.routes` | 2,904 | `saved.write` | airport pairs |
| `forecast.202610.saved_at` | 2026-12-28T18:29:25-06:00 | `saved.write` |  |
| `forecast.202610.sha256` | 7c6bf9cba09ff9cc87b249212e318581f31ea39f4019ab5050d6930d425cb61e | `saved.write` |  |

## late

| Key | Shown as | Made by | Note |
|---|---|---|---|
| `late.AA.gap` | +43% | `windows.gap` | late fares against middle ones on the same 11,350 routes and months |
| `late.AA.lower` | 1% | `windows.gap` | share of routes and months where the late fare was lower |
| `late.AS.gap` | +46% | `windows.gap` | late fares against middle ones on the same 4,113 routes and months |
| `late.AS.lower` | 1% | `windows.gap` | share of routes and months where the late fare was lower |
| `late.B6.gap` | +42% | `windows.gap` | late fares against middle ones on the same 2,346 routes and months |
| `late.B6.lower` | 2% | `windows.gap` | share of routes and months where the late fare was lower |
| `late.DL.gap` | +52% | `windows.gap` | late fares against middle ones on the same 9,705 routes and months |
| `late.DL.lower` | 1% | `windows.gap` | share of routes and months where the late fare was lower |
| `late.F9.gap` | +46% | `windows.gap` | late fares against middle ones on the same 4,635 routes and months |
| `late.F9.lower` | 6% | `windows.gap` | share of routes and months where the late fare was lower |
| `late.G4.gap` | -23% | `windows.gap` | late fares against middle ones on the same 6,275 routes and months |
| `late.G4.less` | 23% | `report.register_windows` |  |
| `late.G4.lower` | 89% | `windows.gap` | share of routes and months where the late fare was lower |
| `late.MX.gap` | +32% | `windows.gap` | late fares against middle ones on the same 3,537 routes and months |
| `late.MX.lower` | 7% | `windows.gap` | share of routes and months where the late fare was lower |
| `late.NK.gap` | +54% | `windows.gap` | late fares against middle ones on the same 1,916 routes and months |
| `late.NK.lower` | 3% | `windows.gap` | share of routes and months where the late fare was lower |
| `late.SY.gap` | +28% | `windows.gap` | late fares against middle ones on the same 677 routes and months |
| `late.SY.lower` | 7% | `windows.gap` | share of routes and months where the late fare was lower |
| `late.UA.gap` | +43% | `windows.gap` | late fares against middle ones on the same 8,565 routes and months |
| `late.UA.lower` | 1% | `windows.gap` | share of routes and months where the late fare was lower |
| `late.WN.gap` | +70% | `windows.gap` | late fares against middle ones on the same 11,235 routes and months |
| `late.WN.lower` | 1% | `windows.gap` | share of routes and months where the late fare was lower |
| `late.XP.gap` | +43% | `windows.gap` | late fares against middle ones on the same 866 routes and months |
| `late.XP.lower` | 7% | `windows.gap` | share of routes and months where the late fare was lower |
| `late.others` | 11 | `report.register_windows` | airlines other than Allegiant |
| `late.others_high` | 70% | `report.register_windows` | the largest |
| `late.others_low` | 28% | `report.register_windows` | the smallest of their gaps |

## normal

| Key | Shown as | Made by | Note |
|---|---|---|---|
| `normal.2025.curve` | 16.1% | `normal.miss` | July to December 2025, used to choose |
| `normal.2025.regression` | 13.5% | `normal.miss` | July to December 2025, used to choose |
| `normal.2025.trees` | 11.4% | `normal.miss` | July to December 2025, used to choose |
| `normal.adds` | yes | `normal.compare` |  |
| `normal.curve` | 16.6% | `normal.miss` | average miss on unseen routes, January to September 2026 |
| `normal.gap` | 4.9 points | `normal.compare` | how much smaller the model's miss is than the curve's |
| `normal.interval` | 4.4 to 5.5 points | `normal.compare` | 95% interval from redrawing whole routes |
| `normal.regression` | 13.7% | `normal.miss` | average miss on unseen routes, January to September 2026 |
| `normal.routes` | 3,646 | `normal.compare` | airport pairs |
| `normal.trees` | 11.7% | `normal.miss` | average miss on unseen routes, January to September 2026 |

## passes

| Key | Shown as | Made by | Note |
|---|---|---|---|
| `passes.frontier_late_fare_with` | $131 | `report.register_passes` |  |
| `passes.frontier_late_fare_without` | $159 | `report.register_passes` |  |
| `passes.frontier_late_share` | 20% | `report.register_passes` | of Frontier's late tickets in 202609 |
| `passes.tickets` | 603,124 | `report.register_passes` | the airline's own part is under $1 each way |

## ranges

| Key | Shown as | Made by | Note |
|---|---|---|---|
| `ranges.202601` | 66% | `grade.held` |  |
| `ranges.202602` | 80% | `grade.held` |  |
| `ranges.202603` | 73% | `grade.held` |  |
| `ranges.202604` | 81% | `grade.held` |  |
| `ranges.202605` | 85% | `grade.held` |  |
| `ranges.202606` | 86% | `grade.held` |  |
| `ranges.202607` | 93% | `grade.held` |  |
| `ranges.202608` | 90% | `grade.held` |  |
| `ranges.202609` | 87% | `grade.held` |  |
| `ranges.best` | 93% | `grade.held` |  |
| `ranges.held` | 83% | `grade.held` | made to hold 80% |
| `ranges.worst` | 66% | `grade.held` |  |

## reissues

| Key | Shown as | Made by | Note |
|---|---|---|---|
| `reissues.202507` | 0.04% | `report.register_reissues` | release 4 against release 15, 11,569 groups |
| `reissues.202508` | 0.05% | `report.register_reissues` | release 2 against release 16, 10,885 groups |
| `reissues.202509` | 0.04% | `report.register_reissues` | release 2 against release 17, 9,910 groups |
| `reissues.202510` | 0.04% | `report.register_reissues` | release 3 against release 5, 10,669 groups |
| `reissues.202511` | 0.05% | `report.register_reissues` | release 1 against release 15, 10,424 groups |
| `reissues.202512` | 0.06% | `report.register_reissues` | release 1 against release 10, 10,744 groups |
| `reissues.largest` | 0.06% | `report.register_reissues` | the largest of those months |
| `reissues.months` | 6 | `report.register_reissues` |  |

## review

| Key | Shown as | Made by | Note |
|---|---|---|---|
| `review.AA.first.fare` | $681 | `normal.review` |  |
| `review.AA.first.gap` | +67% | `normal.review` |  |
| `review.AA.first.normal` | $407 | `normal.review` |  |
| `review.AA.first.passengers` | 8,200 | `normal.review` | estimated, July to September 2026 |
| `review.AA.first.route` | New York JFK to Orange County | `normal.review` | American, JFK and SNA |
| `review.AA.first.year_ago` | +66% | `normal.review` | the gap in the same months of 2025 |
| `review.AA.typical` | 6% | `report.register_normal` | half of the airline's routes are closer to normal than this |
| `review.AS.first.fare` | $783 | `normal.review` |  |
| `review.AS.first.gap` | +106% | `normal.review` |  |
| `review.AS.first.normal` | $381 | `normal.review` |  |
| `review.AS.first.passengers` | 6,400 | `normal.review` | estimated, July to September 2026 |
| `review.AS.first.route` | Honolulu to Pago Pago | `normal.review` | Alaska, HNL and PPG |
| `review.AS.first.year_ago` | +111% | `normal.review` | the gap in the same months of 2025 |
| `review.AS.typical` | 7% | `report.register_normal` | half of the airline's routes are closer to normal than this |
| `review.B6.first.fare` | $118 | `normal.review` |  |
| `review.B6.first.gap` | -55% | `normal.review` |  |
| `review.B6.first.normal` | $259 | `normal.review` |  |
| `review.B6.first.passengers` | 5,000 | `normal.review` | estimated, July to September 2026 |
| `review.B6.first.route` | San Juan to St. Croix | `normal.review` | JetBlue, SJU and STX |
| `review.B6.first.year_ago` | -70% | `normal.review` | the gap in the same months of 2025 |
| `review.B6.typical` | 8% | `report.register_normal` | half of the airline's routes are closer to normal than this |
| `review.DL.first.fare` | $152 | `normal.review` |  |
| `review.DL.first.gap` | -42% | `normal.review` |  |
| `review.DL.first.normal` | $260 | `normal.review` |  |
| `review.DL.first.passengers` | 800 | `normal.review` | estimated, July to September 2026 |
| `review.DL.first.route` | Brainerd, Minn. to Minneapolis | `normal.review` | Delta, BRD and MSP |
| `review.DL.first.year_ago` | -42% | `normal.review` | the gap in the same months of 2025 |
| `review.DL.typical` | 8% | `report.register_normal` | half of the airline's routes are closer to normal than this |
| `review.F9.first.fare` | $136 | `normal.review` |  |
| `review.F9.first.gap` | +58% | `normal.review` |  |
| `review.F9.first.normal` | $86 | `normal.review` |  |
| `review.F9.first.passengers` | 10,600 | `normal.review` | estimated, July to September 2026 |
| `review.F9.first.route` | Las Vegas to Ontario, Calif. | `normal.review` | Frontier, LAS and ONT |
| `review.F9.first.year_ago` | +12% | `normal.review` | the gap in the same months of 2025 |
| `review.F9.typical` | 9% | `report.register_normal` | half of the airline's routes are closer to normal than this |
| `review.G4.first.fare` | $29 | `normal.review` |  |
| `review.G4.first.gap` | -64% | `normal.review` |  |
| `review.G4.first.normal` | $80 | `normal.review` |  |
| `review.G4.first.passengers` | 1,400 | `normal.review` | estimated, July to September 2026 |
| `review.G4.first.route` | Fort Lauderdale to Huntsville | `normal.review` | Allegiant, FLL and HSV |
| `review.G4.first.year_ago` | none | `normal.review` | the gap in the same months of 2025 |
| `review.G4.typical` | 16% | `report.register_normal` | half of the airline's routes are closer to normal than this |
| `review.MX.first.fare` | $45 | `normal.review` |  |
| `review.MX.first.gap` | -56% | `normal.review` |  |
| `review.MX.first.normal` | $102 | `normal.review` |  |
| `review.MX.first.passengers` | 4,700 | `normal.review` | estimated, July to September 2026 |
| `review.MX.first.route` | Washington Dulles to Ogdensburg, N.Y. | `normal.review` | Breeze, IAD and OGS |
| `review.MX.first.year_ago` | -65% | `normal.review` | the gap in the same months of 2025 |
| `review.MX.typical` | 13% | `report.register_normal` | half of the airline's routes are closer to normal than this |
| `review.SY.first.fare` | $128 | `normal.review` |  |
| `review.SY.first.gap` | -30% | `normal.review` |  |
| `review.SY.first.normal` | $183 | `normal.review` |  |
| `review.SY.first.passengers` | 600 | `normal.review` | estimated, July to September 2026 |
| `review.SY.first.route` | Austin to Minneapolis | `normal.review` | Sun Country, AUS and MSP |
| `review.SY.first.year_ago` | -14% | `normal.review` | the gap in the same months of 2025 |
| `review.SY.typical` | 7% | `report.register_normal` | half of the airline's routes are closer to normal than this |
| `review.UA.first.fare` | $1,513 | `normal.review` |  |
| `review.UA.first.gap` | +105% | `normal.review` |  |
| `review.UA.first.normal` | $737 | `normal.review` |  |
| `review.UA.first.passengers` | 5,100 | `normal.review` | estimated, July to September 2026 |
| `review.UA.first.route` | Guam to Honolulu | `normal.review` | United, GUM and HNL |
| `review.UA.first.year_ago` | +126% | `normal.review` | the gap in the same months of 2025 |
| `review.UA.typical` | 6% | `report.register_normal` | half of the airline's routes are closer to normal than this |
| `review.WN.first.fare` | $137 | `normal.review` |  |
| `review.WN.first.gap` | -37% | `normal.review` |  |
| `review.WN.first.normal` | $219 | `normal.review` |  |
| `review.WN.first.passengers` | 10,200 | `normal.review` | estimated, July to September 2026 |
| `review.WN.first.route` | San Diego to Santa Rosa | `normal.review` | Southwest, SAN and STS |
| `review.WN.first.year_ago` | none | `normal.review` | the gap in the same months of 2025 |
| `review.WN.typical` | 7% | `report.register_normal` | half of the airline's routes are closer to normal than this |
| `review.XP.first.fare` | $63 | `normal.review` |  |
| `review.XP.first.gap` | -39% | `normal.review` |  |
| `review.XP.first.normal` | $102 | `normal.review` |  |
| `review.XP.first.passengers` | 3,400 | `normal.review` | estimated, July to September 2026 |
| `review.XP.first.route` | Wilmington, N.C. to Tampa | `normal.review` | Avelo, ILM and TPA |
| `review.XP.first.year_ago` | -9% | `normal.review` | the gap in the same months of 2025 |
| `review.XP.typical` | 12% | `report.register_normal` | half of the airline's routes are closer to normal than this |
| `review.airlines` | 11 | `normal.review` |  |
| `review.compared` | 4,538 | `normal.review` | airline and route, July to September 2026 |
| `review.listed` | 275 | `normal.review` |  |
| `review.no_year_ago` | 69 | `report.register_normal` | listed routes with too few passengers a year earlier, or none |
| `review.same_side` | 89% | `report.register_normal` | listed routes on the same side of normal in the same months of 2025, of those with a number then |

## scores

| Key | Shown as | Made by | Note |
|---|---|---|---|
| `scores.last_month.dollars` | $20.53 | `grade.other_scores` | average miss in dollars |
| `scores.last_month.within10` | 66% | `grade.other_scores` | passengers in groups called within 10% |
| `scores.regression.dollars` | $18.93 | `grade.other_scores` | average miss in dollars |
| `scores.regression.within10` | 69% | `grade.other_scores` | passengers in groups called within 10% |
| `scores.unavoidable` | 1.1% | `grade.unavoidable` | the miss a perfect forecast would still have, because each average is a sample |

## test

| Key | Shown as | Made by | Note |
|---|---|---|---|
| `test.202509.airline_part` | 8.78% | `report.register_test` |  |
| `test.202509.blend` | 8.45% | `report.register_test` |  |
| `test.202509.groups` | 10,138 | `report.register_test` |  |
| `test.202509.last_month` | 8.67% | `report.register_test` |  |
| `test.202509.regression` | 8.47% | `report.register_test` |  |
| `test.202509.signed` | +2.5% | `report.register_test` | average signed miss of the model. Plus means it called fares too high |
| `test.202509.steady` | 8.66% | `report.register_test` |  |
| `test.202509.trees` | 8.46% | `report.register_test` |  |
| `test.202510.airline_part` | 8.01% | `report.register_test` |  |
| `test.202510.blend` | 7.77% | `report.register_test` |  |
| `test.202510.groups` | 9,767 | `report.register_test` |  |
| `test.202510.last_month` | 8.82% | `report.register_test` |  |
| `test.202510.regression` | 7.71% | `report.register_test` |  |
| `test.202510.signed` | -1.7% | `report.register_test` | average signed miss of the model. Plus means it called fares too high |
| `test.202510.steady` | 8.79% | `report.register_test` |  |
| `test.202510.trees` | 7.91% | `report.register_test` |  |
| `test.202511.airline_part` | 11.66% | `report.register_test` |  |
| `test.202511.blend` | 11.22% | `report.register_test` |  |
| `test.202511.groups` | 10,367 | `report.register_test` |  |
| `test.202511.last_month` | 11.07% | `report.register_test` |  |
| `test.202511.regression` | 11.19% | `report.register_test` |  |
| `test.202511.signed` | -8.9% | `report.register_test` | average signed miss of the model. Plus means it called fares too high |
| `test.202511.steady` | 11.04% | `report.register_test` |  |
| `test.202511.trees` | 11.29% | `report.register_test` |  |
| `test.202512.airline_part` | 8.15% | `report.register_test` |  |
| `test.202512.blend` | 7.92% | `report.register_test` |  |
| `test.202512.groups` | 10,251 | `report.register_test` |  |
| `test.202512.last_month` | 8.21% | `report.register_test` |  |
| `test.202512.regression` | 7.89% | `report.register_test` |  |
| `test.202512.signed` | -1.0% | `report.register_test` | average signed miss of the model. Plus means it called fares too high |
| `test.202512.steady` | 8.21% | `report.register_test` |  |
| `test.202512.trees` | 8.03% | `report.register_test` |  |
| `test.202601.airline_part` | 14.17% | `report.register_test` |  |
| `test.202601.blend` | 13.96% | `report.register_test` |  |
| `test.202601.groups` | 10,006 | `report.register_test` |  |
| `test.202601.last_month` | 14.19% | `report.register_test` |  |
| `test.202601.regression` | 14.10% | `report.register_test` |  |
| `test.202601.signed` | +11.1% | `report.register_test` | average signed miss of the model. Plus means it called fares too high |
| `test.202601.steady` | 14.09% | `report.register_test` |  |
| `test.202601.trees` | 13.91% | `report.register_test` |  |
| `test.202602.airline_part` | 10.33% | `report.register_test` |  |
| `test.202602.blend` | 9.88% | `report.register_test` |  |
| `test.202602.groups` | 8,943 | `report.register_test` |  |
| `test.202602.last_month` | 10.46% | `report.register_test` |  |
| `test.202602.regression` | 9.85% | `report.register_test` |  |
| `test.202602.signed` | -2.6% | `report.register_test` | average signed miss of the model. Plus means it called fares too high |
| `test.202602.steady` | 10.37% | `report.register_test` |  |
| `test.202602.trees` | 9.99% | `report.register_test` |  |
| `test.202603.airline_part` | 11.26% | `report.register_test` |  |
| `test.202603.blend` | 10.56% | `report.register_test` |  |
| `test.202603.groups` | 9,382 | `report.register_test` |  |
| `test.202603.last_month` | 12.21% | `report.register_test` |  |
| `test.202603.regression` | 10.46% | `report.register_test` |  |
| `test.202603.signed` | -7.2% | `report.register_test` | average signed miss of the model. Plus means it called fares too high |
| `test.202603.steady` | 12.12% | `report.register_test` |  |
| `test.202603.trees` | 10.77% | `report.register_test` |  |
| `test.202604.airline_part` | 10.39% | `report.register_test` |  |
| `test.202604.blend` | 9.96% | `report.register_test` |  |
| `test.202604.groups` | 9,801 | `report.register_test` |  |
| `test.202604.last_month` | 10.02% | `report.register_test` |  |
| `test.202604.regression` | 10.07% | `report.register_test` |  |
| `test.202604.signed` | +4.4% | `report.register_test` | average signed miss of the model. Plus means it called fares too high |
| `test.202604.steady` | 9.92% | `report.register_test` |  |
| `test.202604.trees` | 9.96% | `report.register_test` |  |
| `test.202605.airline_part` | 9.79% | `report.register_test` |  |
| `test.202605.blend` | 8.91% | `report.register_test` |  |
| `test.202605.groups` | 9,554 | `report.register_test` |  |
| `test.202605.last_month` | 9.82% | `report.register_test` |  |
| `test.202605.regression` | 8.84% | `report.register_test` |  |
| `test.202605.signed` | +3.4% | `report.register_test` | average signed miss of the model. Plus means it called fares too high |
| `test.202605.steady` | 9.75% | `report.register_test` |  |
| `test.202605.trees` | 9.13% | `report.register_test` |  |
| `test.202606.airline_part` | 8.56% | `report.register_test` |  |
| `test.202606.blend` | 8.29% | `report.register_test` |  |
| `test.202606.groups` | 9,970 | `report.register_test` |  |
| `test.202606.last_month` | 9.06% | `report.register_test` |  |
| `test.202606.regression` | 8.34% | `report.register_test` |  |
| `test.202606.signed` | -4.6% | `report.register_test` | average signed miss of the model. Plus means it called fares too high |
| `test.202606.steady` | 9.05% | `report.register_test` |  |
| `test.202606.trees` | 8.36% | `report.register_test` |  |
| `test.202607.airline_part` | 5.95% | `report.register_test` |  |
| `test.202607.blend` | 5.79% | `report.register_test` |  |
| `test.202607.groups` | 10,775 | `report.register_test` |  |
| `test.202607.last_month` | 6.06% | `report.register_test` |  |
| `test.202607.regression` | 5.87% | `report.register_test` |  |
| `test.202607.signed` | +0.2% | `report.register_test` | average signed miss of the model. Plus means it called fares too high |
| `test.202607.steady` | 6.05% | `report.register_test` |  |
| `test.202607.trees` | 5.80% | `report.register_test` |  |
| `test.202608.airline_part` | 6.59% | `report.register_test` |  |
| `test.202608.blend` | 6.33% | `report.register_test` |  |
| `test.202608.groups` | 10,789 | `report.register_test` |  |
| `test.202608.last_month` | 8.88% | `report.register_test` |  |
| `test.202608.moved` | 6.59% | `report.register_test` |  |
| `test.202608.regression` | 6.45% | `report.register_test` |  |
| `test.202608.signed` | +1.2% | `report.register_test` | average signed miss of the model. Plus means it called fares too high |
| `test.202608.steady` | 8.87% | `report.register_test` |  |
| `test.202608.trees` | 6.32% | `report.register_test` |  |
| `test.202609.airline_part` | 7.41% | `report.register_test` |  |
| `test.202609.blend` | 6.73% | `report.register_test` |  |
| `test.202609.groups` | 9,795 | `report.register_test` |  |
| `test.202609.last_month` | 7.53% | `report.register_test` |  |
| `test.202609.moved` | 7.55% | `report.register_test` |  |
| `test.202609.regression` | 6.79% | `report.register_test` |  |
| `test.202609.signed` | -0.8% | `report.register_test` | average signed miss of the model. Plus means it called fares too high |
| `test.202609.steady` | 7.51% | `report.register_test` |  |
| `test.202609.trees` | 6.80% | `report.register_test` |  |
| `test.all.airline_part` | 9.28% | `report.register_test` | January to September 2026 |
| `test.all.blend` | 8.82% | `report.register_test` | January to September 2026 |
| `test.all.groups` | 89,015 | `report.register_test` |  |
| `test.all.last_month` | 9.70% | `report.register_test` | January to September 2026 |
| `test.all.regression` | 8.86% | `report.register_test` | January to September 2026 |
| `test.all.steady` | 9.65% | `report.register_test` | January to September 2026 |
| `test.all.trees` | 8.90% | `report.register_test` | January to September 2026 |
| `test.second.airline_part` | 6.99% | `report.register_test` | August and September 2026 |
| `test.second.blend` | 6.52% | `report.register_test` | August and September 2026 |
| `test.second.last_month` | 8.22% | `report.register_test` | August and September 2026 |
| `test.second.moved` | 7.06% | `report.register_test` | August and September 2026 |
| `test.second.regression` | 6.62% | `report.register_test` | August and September 2026 |
| `test.second.steady` | 8.21% | `report.register_test` | August and September 2026 |
| `test.second.trees` | 6.55% | `report.register_test` | August and September 2026 |
