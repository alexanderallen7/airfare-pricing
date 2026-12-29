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
