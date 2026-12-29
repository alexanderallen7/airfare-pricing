# Results

Every number cited in the README, with the function that made it. This file is written by `python -m fares results`. Do not edit it by hand.
The exact values are in [results/results.json](results/results.json) under the same keys.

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
| `clean.airline.AA.last_month` | 7.2% | `report.register_test` |  |
| `clean.airline.AA.model` | 6.9% | `report.register_test` | 15,056 groups |
| `clean.airline.AS.last_month` | 8.9% | `report.register_test` |  |
| `clean.airline.AS.model` | 7.8% | `report.register_test` | 6,493 groups |
| `clean.airline.B6.last_month` | 10.4% | `report.register_test` |  |
| `clean.airline.B6.model` | 9.7% | `report.register_test` | 3,865 groups |
| `clean.airline.DL.last_month` | 7.8% | `report.register_test` |  |
| `clean.airline.DL.model` | 7.2% | `report.register_test` | 13,709 groups |
| `clean.airline.F9.last_month` | 16.3% | `report.register_test` |  |
| `clean.airline.F9.model` | 15.4% | `report.register_test` | 5,509 groups |
| `clean.airline.G4.last_month` | 22.0% | `report.register_test` |  |
| `clean.airline.G4.model` | 19.8% | `report.register_test` | 7,570 groups |
| `clean.airline.MX.last_month` | 14.9% | `report.register_test` |  |
| `clean.airline.MX.model` | 12.9% | `report.register_test` | 4,564 groups |
| `clean.airline.NK.last_month` | 17.1% | `report.register_test` |  |
| `clean.airline.NK.model` | 16.4% | `report.register_test` | 1,305 groups |
| `clean.airline.SY.last_month` | 12.5% | `report.register_test` |  |
| `clean.airline.SY.model` | 11.3% | `report.register_test` | 906 groups |
| `clean.airline.UA.last_month` | 7.7% | `report.register_test` |  |
| `clean.airline.UA.model` | 7.2% | `report.register_test` | 11,912 groups |
| `clean.airline.WN.last_month` | 8.2% | `report.register_test` |  |
| `clean.airline.WN.model` | 7.1% | `report.register_test` | 16,516 groups |
| `clean.airline.XP.last_month` | 16.7% | `report.register_test` |  |
| `clean.airline.XP.model` | 13.6% | `report.register_test` | 1,019 groups |
| `clean.decision.adds` | yes | `grade.decide` | whether the model beat both simple rules |
| `clean.decision.check.airline_months` | 250 | `grade.decide` |  |
| `clean.decision.check.gap` | 0.60 points | `grade.decide` | how much smaller the model's miss is |
| `clean.decision.check.interval` | 0.41 to 0.79 points | `grade.decide` | 95% interval over 250 airline-months |
| `clean.decision.last_month.airline_months` | 250 | `grade.decide` |  |
| `clean.decision.last_month.gap` | 0.84 points | `grade.decide` | how much smaller the model's miss is |
| `clean.decision.last_month.interval` | 0.57 to 1.14 points | `grade.decide` | 95% interval over 250 airline-months |
| `clean.decision.months_won` | 8 of 9 | `report.register_test` | test months where the model's miss was smaller than last month's fare gave |
| `clean.decision.moved.airline_months` | 59 | `grade.decide` |  |
| `clean.decision.moved.gap` | 0.43 points | `grade.decide` | how much smaller the model's miss is |
| `clean.decision.moved.interval` | 0.15 to 0.71 points | `grade.decide` | 95% interval over 59 airline-months |
| `clean.kept` | 123,834,221 | `report.register_near_zero` | tickets in the clean table |
| `clean.months.last_month.interval` | 0.22 to 1.43 points | `grade.by_month` | 95% interval with each of the 9 months as one observation |
| `clean.months.last_month.lead` | 0.83 points | `grade.by_month` | the model's lead over last month's fare, every month counting the same |
| `clean.months.moved.202608` | 0.12 points | `grade.by_month` | the model's lead over the moved fare in one month |
| `clean.months.moved.202609` | 0.75 points | `grade.by_month` | the model's lead over the moved fare in one month |
| `clean.no_index.all` | 9.02% | `models.walk` | the model's miss without the two price indexes |
| `clean.no_index.second` | 6.62% | `models.walk` | the model's miss without the two price indexes |
| `clean.ranges.202601` | 66% | `grade.held` |  |
| `clean.ranges.202602` | 80% | `grade.held` |  |
| `clean.ranges.202603` | 73% | `grade.held` |  |
| `clean.ranges.202604` | 81% | `grade.held` |  |
| `clean.ranges.202605` | 85% | `grade.held` |  |
| `clean.ranges.202606` | 85% | `grade.held` |  |
| `clean.ranges.202607` | 93% | `grade.held` |  |
| `clean.ranges.202608` | 91% | `grade.held` |  |
| `clean.ranges.202609` | 87% | `grade.held` |  |
| `clean.ranges.best` | 93% | `grade.held` |  |
| `clean.ranges.held` | 83% | `grade.held` | made to hold 80% |
| `clean.ranges.worst` | 66% | `grade.held` |  |
| `clean.scores.last_month.dollars` | $20.66 | `grade.other_scores` | average miss in dollars |
| `clean.scores.last_month.within10` | 66% | `grade.other_scores` | passengers in groups called within 10% |
| `clean.scores.level` | 3.9% | `report.register_test` | how far off the model's average over all tickets was in a typical test month, either way |
| `clean.scores.level_recent` | 1.0% | `report.register_test` | the furthest off it was in July, August and September 2026 |
| `clean.scores.regression.dollars` | $19.04 | `grade.other_scores` | average miss in dollars |
| `clean.scores.regression.within10` | 70% | `grade.other_scores` | passengers in groups called within 10% |
| `clean.scores.unavoidable` | 1.1% | `grade.unavoidable` | the miss a perfect forecast would still have, because each average is a sample |
| `clean.test.202509.airline_part` | 8.71% | `report.register_test` |  |
| `clean.test.202509.blend` | 8.39% | `report.register_test` |  |
| `clean.test.202509.groups` | 10,138 | `report.register_test` |  |
| `clean.test.202509.last_month` | 8.61% | `report.register_test` |  |
| `clean.test.202509.regression` | 8.41% | `report.register_test` |  |
| `clean.test.202509.signed` | +2.4% | `report.register_test` | average signed miss of the model. Plus means it called fares too high |
| `clean.test.202509.steady` | 8.60% | `report.register_test` |  |
| `clean.test.202509.trees` | 8.40% | `report.register_test` |  |
| `clean.test.202510.airline_part` | 8.00% | `report.register_test` |  |
| `clean.test.202510.blend` | 7.76% | `report.register_test` |  |
| `clean.test.202510.groups` | 9,764 | `report.register_test` |  |
| `clean.test.202510.last_month` | 8.81% | `report.register_test` |  |
| `clean.test.202510.regression` | 7.70% | `report.register_test` |  |
| `clean.test.202510.signed` | -1.7% | `report.register_test` | average signed miss of the model. Plus means it called fares too high |
| `clean.test.202510.steady` | 8.78% | `report.register_test` |  |
| `clean.test.202510.trees` | 7.91% | `report.register_test` |  |
| `clean.test.202511.airline_part` | 11.67% | `report.register_test` |  |
| `clean.test.202511.blend` | 11.23% | `report.register_test` |  |
| `clean.test.202511.groups` | 10,365 | `report.register_test` |  |
| `clean.test.202511.last_month` | 11.08% | `report.register_test` |  |
| `clean.test.202511.regression` | 11.20% | `report.register_test` |  |
| `clean.test.202511.signed` | -8.8% | `report.register_test` | average signed miss of the model. Plus means it called fares too high |
| `clean.test.202511.steady` | 11.05% | `report.register_test` |  |
| `clean.test.202511.trees` | 11.31% | `report.register_test` |  |
| `clean.test.202512.airline_part` | 8.12% | `report.register_test` |  |
| `clean.test.202512.blend` | 7.90% | `report.register_test` |  |
| `clean.test.202512.groups` | 10,245 | `report.register_test` |  |
| `clean.test.202512.last_month` | 8.17% | `report.register_test` |  |
| `clean.test.202512.regression` | 7.86% | `report.register_test` |  |
| `clean.test.202512.signed` | -0.9% | `report.register_test` | average signed miss of the model. Plus means it called fares too high |
| `clean.test.202512.steady` | 8.18% | `report.register_test` |  |
| `clean.test.202512.trees` | 8.02% | `report.register_test` |  |
| `clean.test.202601.airline_part` | 14.12% | `report.register_test` |  |
| `clean.test.202601.blend` | 13.92% | `report.register_test` |  |
| `clean.test.202601.groups` | 10,001 | `report.register_test` |  |
| `clean.test.202601.last_month` | 14.15% | `report.register_test` |  |
| `clean.test.202601.regression` | 14.04% | `report.register_test` |  |
| `clean.test.202601.signed` | +10.9% | `report.register_test` | average signed miss of the model. Plus means it called fares too high |
| `clean.test.202601.steady` | 14.05% | `report.register_test` |  |
| `clean.test.202601.trees` | 13.87% | `report.register_test` |  |
| `clean.test.202602.airline_part` | 10.26% | `report.register_test` |  |
| `clean.test.202602.blend` | 9.80% | `report.register_test` |  |
| `clean.test.202602.groups` | 8,939 | `report.register_test` |  |
| `clean.test.202602.last_month` | 10.40% | `report.register_test` |  |
| `clean.test.202602.regression` | 9.78% | `report.register_test` |  |
| `clean.test.202602.signed` | -2.7% | `report.register_test` | average signed miss of the model. Plus means it called fares too high |
| `clean.test.202602.steady` | 10.31% | `report.register_test` |  |
| `clean.test.202602.trees` | 9.91% | `report.register_test` |  |
| `clean.test.202603.airline_part` | 11.22% | `report.register_test` |  |
| `clean.test.202603.blend` | 10.51% | `report.register_test` |  |
| `clean.test.202603.groups` | 9,380 | `report.register_test` |  |
| `clean.test.202603.last_month` | 12.17% | `report.register_test` |  |
| `clean.test.202603.regression` | 10.41% | `report.register_test` |  |
| `clean.test.202603.signed` | -7.2% | `report.register_test` | average signed miss of the model. Plus means it called fares too high |
| `clean.test.202603.steady` | 12.07% | `report.register_test` |  |
| `clean.test.202603.trees` | 10.72% | `report.register_test` |  |
| `clean.test.202604.airline_part` | 10.37% | `report.register_test` |  |
| `clean.test.202604.blend` | 9.95% | `report.register_test` |  |
| `clean.test.202604.groups` | 9,796 | `report.register_test` |  |
| `clean.test.202604.last_month` | 10.00% | `report.register_test` |  |
| `clean.test.202604.regression` | 10.06% | `report.register_test` |  |
| `clean.test.202604.signed` | +4.4% | `report.register_test` | average signed miss of the model. Plus means it called fares too high |
| `clean.test.202604.steady` | 9.90% | `report.register_test` |  |
| `clean.test.202604.trees` | 9.95% | `report.register_test` |  |
| `clean.test.202605.airline_part` | 9.79% | `report.register_test` |  |
| `clean.test.202605.blend` | 8.90% | `report.register_test` |  |
| `clean.test.202605.groups` | 9,545 | `report.register_test` |  |
| `clean.test.202605.last_month` | 9.82% | `report.register_test` |  |
| `clean.test.202605.regression` | 8.84% | `report.register_test` |  |
| `clean.test.202605.signed` | +3.3% | `report.register_test` | average signed miss of the model. Plus means it called fares too high |
| `clean.test.202605.steady` | 9.75% | `report.register_test` |  |
| `clean.test.202605.trees` | 9.12% | `report.register_test` |  |
| `clean.test.202606.airline_part` | 8.66% | `report.register_test` |  |
| `clean.test.202606.blend` | 8.38% | `report.register_test` |  |
| `clean.test.202606.groups` | 9,967 | `report.register_test` |  |
| `clean.test.202606.last_month` | 9.17% | `report.register_test` |  |
| `clean.test.202606.regression` | 8.44% | `report.register_test` |  |
| `clean.test.202606.signed` | -4.7% | `report.register_test` | average signed miss of the model. Plus means it called fares too high |
| `clean.test.202606.steady` | 9.15% | `report.register_test` |  |
| `clean.test.202606.trees` | 8.45% | `report.register_test` |  |
| `clean.test.202607.airline_part` | 5.99% | `report.register_test` |  |
| `clean.test.202607.blend` | 5.81% | `report.register_test` |  |
| `clean.test.202607.groups` | 10,774 | `report.register_test` |  |
| `clean.test.202607.last_month` | 6.12% | `report.register_test` |  |
| `clean.test.202607.regression` | 5.89% | `report.register_test` |  |
| `clean.test.202607.signed` | +0.3% | `report.register_test` | average signed miss of the model. Plus means it called fares too high |
| `clean.test.202607.steady` | 6.10% | `report.register_test` |  |
| `clean.test.202607.trees` | 5.84% | `report.register_test` |  |
| `clean.test.202608.airline_part` | 6.49% | `report.register_test` |  |
| `clean.test.202608.blend` | 6.26% | `report.register_test` |  |
| `clean.test.202608.groups` | 10,875 | `report.register_test` |  |
| `clean.test.202608.last_month` | 8.74% | `report.register_test` |  |
| `clean.test.202608.moved` | 6.50% | `report.register_test` |  |
| `clean.test.202608.regression` | 6.37% | `report.register_test` |  |
| `clean.test.202608.signed` | +1.0% | `report.register_test` | average signed miss of the model. Plus means it called fares too high |
| `clean.test.202608.steady` | 8.73% | `report.register_test` |  |
| `clean.test.202608.trees` | 6.25% | `report.register_test` |  |
| `clean.test.202609.airline_part` | 7.41% | `report.register_test` |  |
| `clean.test.202609.blend` | 6.74% | `report.register_test` |  |
| `clean.test.202609.groups` | 9,787 | `report.register_test` |  |
| `clean.test.202609.last_month` | 7.53% | `report.register_test` |  |
| `clean.test.202609.moved` | 7.56% | `report.register_test` |  |
| `clean.test.202609.regression` | 6.81% | `report.register_test` |  |
| `clean.test.202609.signed` | -0.8% | `report.register_test` | average signed miss of the model. Plus means it called fares too high |
| `clean.test.202609.steady` | 7.51% | `report.register_test` |  |
| `clean.test.202609.trees` | 6.82% | `report.register_test` |  |
| `clean.test.all.airline_part` | 9.26% | `report.register_test` | January to September 2026 |
| `clean.test.all.blend` | 8.81% | `report.register_test` | January to September 2026 |
| `clean.test.all.groups` | 89,064 | `report.register_test` |  |
| `clean.test.all.last_month` | 9.69% | `report.register_test` | January to September 2026 |
| `clean.test.all.regression` | 8.85% | `report.register_test` | January to September 2026 |
| `clean.test.all.steady` | 9.64% | `report.register_test` | January to September 2026 |
| `clean.test.all.trees` | 8.89% | `report.register_test` | January to September 2026 |
| `clean.test.second.airline_part` | 6.93% | `report.register_test` | August and September 2026 |
| `clean.test.second.blend` | 6.49% | `report.register_test` | August and September 2026 |
| `clean.test.second.last_month` | 8.15% | `report.register_test` | August and September 2026 |
| `clean.test.second.moved` | 7.01% | `report.register_test` | August and September 2026 |
| `clean.test.second.regression` | 6.59% | `report.register_test` | August and September 2026 |
| `clean.test.second.steady` | 8.14% | `report.register_test` | August and September 2026 |
| `clean.test.second.trees` | 6.52% | `report.register_test` | August and September 2026 |
| `clean.weights.all` | 7.50% | `models.with_weights` | August and September 2026 with 1.0 on the airline's difference a year earlier and 1.0 on the route's, in place of 0.7 and 0.3 |
| `clean.weights.half` | 6.77% | `models.with_weights` | August and September 2026 with 0.5 on the airline's difference a year earlier and 0.0 on the route's, in place of 0.7 and 0.3 |
| `clean.weights.no_route_past` | 6.71% | `models.with_weights` | August and September 2026 with 1.0 on the airline's difference a year earlier and 0.0 on the route's, in place of 0.7 and 0.3 |
| `clean.weights.none` | 7.05% | `models.with_weights` | August and September 2026 with 0.0 on the airline's difference a year earlier and 0.0 on the route's, in place of 0.7 and 0.3 |

## current

| Key | Shown as | Made by | Note |
|---|---|---|---|
| `current.airlines` | 27 | `sitedata.register` |  |
| `current.all.change` | +3.6% | `sitedata.register` |  |
| `current.all.fare` | $274 | `sitedata.register` | weighted by last month's passengers |
| `current.all.last_month` | $265 | `sitedata.register` | weighted by last month's passengers |
| `current.due_on` | January 15, 2027 | `sitedata.register` |  |
| `current.early.change` | +1.2% | `sitedata.register` |  |
| `current.early.fare` | $236 | `sitedata.register` | weighted by last month's passengers |
| `current.early.last_month` | $233 | `sitedata.register` | weighted by last month's passengers |
| `current.groups` | 9,707 | `sitedata.register` | one airline, one route, one booking window |
| `current.last_month_short` | September | `sitedata.register` |  |
| `current.late.change` | +3.0% | `sitedata.register` |  |
| `current.late.fare` | $326 | `sitedata.register` | weighted by last month's passengers |
| `current.late.last_month` | $316 | `sitedata.register` | weighted by last month's passengers |
| `current.middle.change` | +5.0% | `sitedata.register` |  |
| `current.middle.fare` | $226 | `sitedata.register` | weighted by last month's passengers |
| `current.middle.last_month` | $215 | `sitedata.register` | weighted by last month's passengers |
| `current.month_name` | October 2026 | `sitedata.register` |  |
| `current.month_short` | October | `sitedata.register` |  |
| `current.name` | 2026-10-clean | `sitedata.register` |  |
| `current.proof` | in Bitcoin block 982,091 | `sitedata.register` |  |
| `current.public_on` | December 29, 2026 | `sitedata.register` |  |
| `current.routes` | 2,904 | `sitedata.register` | airport pairs |
| `current.saved_on` | December 28, 2026 | `sitedata.register` |  |
| `current.sha256` | cd869b88f31588d2ea4a8b8bf67a8c2c2d667096ce8ad98d1c737b8593a982f5 | `sitedata.register` |  |
| `current.when` | The real fares should be out around January 15, 2027. | `sitedata.register` |  |
| `current.which` | The current one is for October 2026, with the real fares expected around January 15, 2027. | `sitedata.register` |  |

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

## demand

| Key | Shown as | Made by | Note |
|---|---|---|---|
| `demand.early.both` | 3.21 | `demand.fit` | percent change in passengers for a 1% higher fare. 23,116 changes on 1,928 routes |
| `demand.early.both.F` | 15.0 | `demand.fit` | strength of the instrument. The plan asks for 10 |
| `demand.early.both.interval` | 2.04 to 4.38 | `demand.fit` | 95% |
| `demand.early.changes` | 23,116 | `demand.fit` | changes from one month to the next |
| `demand.early.fuel` | -0.50 | `demand.fit` | percent change in passengers for a 1% higher fare. 23,116 changes on 1,928 routes |
| `demand.early.fuel.F` | 0.04 | `demand.fit` | strength of the instrument. The plan asks for 10 |
| `demand.early.fuel.interval` | -49.65 to 48.65 | `demand.fit` | 95% |
| `demand.early.plain` | 0.34 | `demand.fit` | percent change in passengers for a 1% higher fare. 23,116 changes on 1,928 routes |
| `demand.early.plain.interval` | 0.09 to 0.59 | `demand.fit` | 95% |
| `demand.early.rivals` | 3.21 | `demand.fit` | percent change in passengers for a 1% higher fare. 23,116 changes on 1,928 routes |
| `demand.early.rivals.F` | 30.1 | `demand.fit` | strength of the instrument. The plan asks for 10 |
| `demand.early.rivals.interval` | 2.04 to 4.38 | `demand.fit` | 95% |
| `demand.early.share` | 2.70 | `demand.fit` | percent change in passengers for a 1% higher fare. 23,080 changes on 1,910 routes |
| `demand.early.share.F` | 0.06 | `demand.fit` | strength of the instrument. The plan asks for 10 |
| `demand.early.share.interval` | -22.68 to 28.08 | `demand.fit` | 95% |
| `demand.early.share.used` | no | `demand.verdict` | added after the first result; the instrument is weak; the interval is wider than the published range |
| `demand.early.used` | no | `demand.verdict` | the instrument is weak; the interval is wider than the published range |
| `demand.early.year` | -0.54 | `demand.fit` | percent change in passengers for a 1% higher fare. 5,416 changes on 1,564 routes |
| `demand.early.year.F` | 21.8 | `demand.fit` | strength of the instrument. The plan asks for 10 |
| `demand.early.year.interval` | -1.57 to 0.48 | `demand.fit` | 95% |
| `demand.early.year.used` | no | `demand.verdict` | added after the first result; the interval is wider than the published range |
| `demand.fuel.202601` | $2.03 | `outside.wide` | jet fuel, a gallon |
| `demand.fuel.202604` | $3.93 | `outside.wide` | jet fuel, a gallon |
| `demand.late.both` | 1.96 | `demand.fit` | percent change in passengers for a 1% higher fare. 56,898 changes on 3,456 routes |
| `demand.late.both.F` | 1.6 | `demand.fit` | strength of the instrument. The plan asks for 10 |
| `demand.late.both.interval` | 0.06 to 3.86 | `demand.fit` | 95% |
| `demand.late.changes` | 56,898 | `demand.fit` | changes from one month to the next |
| `demand.late.fuel` | 1.96 | `demand.fit` | percent change in passengers for a 1% higher fare. 56,898 changes on 3,456 routes |
| `demand.late.fuel.F` | 3.2 | `demand.fit` | strength of the instrument. The plan asks for 10 |
| `demand.late.fuel.interval` | 0.06 to 3.87 | `demand.fit` | 95% |
| `demand.late.plain` | -0.21 | `demand.fit` | percent change in passengers for a 1% higher fare. 56,898 changes on 3,456 routes |
| `demand.late.plain.interval` | -0.33 to -0.08 | `demand.fit` | 95% |
| `demand.late.rivals` | 135 | `demand.fit` | percent change in passengers for a 1% higher fare. 56,898 changes on 3,456 routes |
| `demand.late.rivals.F` | 0.00 | `demand.fit` | strength of the instrument. The plan asks for 10 |
| `demand.late.rivals.interval` | -4,269 to 4,540 | `demand.fit` | 95% |
| `demand.late.share` | 1.51 | `demand.fit` | percent change in passengers for a 1% higher fare. 56,524 changes on 3,353 routes |
| `demand.late.share.F` | 3.0 | `demand.fit` | strength of the instrument. The plan asks for 10 |
| `demand.late.share.interval` | -0.47 to 3.50 | `demand.fit` | 95% |
| `demand.late.share.used` | no | `demand.verdict` | added after the first result; the instrument is weak; the interval is wider than the published range |
| `demand.late.used` | no | `demand.verdict` | the instrument is weak; the interval is wider than the published range |
| `demand.late.year` | -2.01 | `demand.fit` | percent change in passengers for a 1% higher fare. 11,373 changes on 2,954 routes |
| `demand.late.year.F` | 37.9 | `demand.fit` | strength of the instrument. The plan asks for 10 |
| `demand.late.year.interval` | -3.54 to -0.48 | `demand.fit` | 95% |
| `demand.late.year.used` | no | `demand.verdict` | added after the first result; the interval is wider than the published range |
| `demand.middle.both` | 2.15 | `demand.fit` | percent change in passengers for a 1% higher fare. 55,017 changes on 3,370 routes |
| `demand.middle.both.F` | 18.5 | `demand.fit` | strength of the instrument. The plan asks for 10 |
| `demand.middle.both.interval` | 0.91 to 3.38 | `demand.fit` | 95% |
| `demand.middle.changes` | 55,017 | `demand.fit` | changes from one month to the next |
| `demand.middle.fuel` | -4.04 | `demand.fit` | percent change in passengers for a 1% higher fare. 55,017 changes on 3,370 routes |
| `demand.middle.fuel.F` | 0.09 | `demand.fit` | strength of the instrument. The plan asks for 10 |
| `demand.middle.fuel.interval` | -43.81 to 35.73 | `demand.fit` | 95% |
| `demand.middle.plain` | -0.07 | `demand.fit` | percent change in passengers for a 1% higher fare. 55,017 changes on 3,370 routes |
| `demand.middle.plain.interval` | -0.26 to 0.12 | `demand.fit` | 95% |
| `demand.middle.rivals` | 2.26 | `demand.fit` | percent change in passengers for a 1% higher fare. 55,017 changes on 3,370 routes |
| `demand.middle.rivals.F` | 20.5 | `demand.fit` | strength of the instrument. The plan asks for 10 |
| `demand.middle.rivals.interval` | 0.85 to 3.68 | `demand.fit` | 95% |
| `demand.middle.share` | 13.72 | `demand.fit` | percent change in passengers for a 1% higher fare. 54,681 changes on 3,269 routes |
| `demand.middle.share.F` | 0.01 | `demand.fit` | strength of the instrument. The plan asks for 10 |
| `demand.middle.share.interval` | -247 to 275 | `demand.fit` | 95% |
| `demand.middle.share.used` | no | `demand.verdict` | added after the first result; the instrument is weak; the interval is wider than the published range |
| `demand.middle.used` | no | `demand.verdict` | the instrument is weak; the interval is wider than the published range |
| `demand.middle.year` | -0.89 | `demand.fit` | percent change in passengers for a 1% higher fare. 11,003 changes on 2,839 routes |
| `demand.middle.year.F` | 5.4 | `demand.fit` | strength of the instrument. The plan asks for 10 |
| `demand.middle.year.interval` | -4.76 to 2.99 | `demand.fit` | 95% |
| `demand.middle.year.used` | no | `demand.verdict` | added after the first result; the instrument is weak; the interval is wider than the published range |
| `demand.windows_used` | 0 | `demand.verdict` | of three windows |

## first

| Key | Shown as | Made by | Note |
|---|---|---|---|
| `first.airline.AA.last_month` | 7.2% | `report.register_test` |  |
| `first.airline.AA.model` | 6.9% | `report.register_test` | 15,042 groups |
| `first.airline.AS.last_month` | 8.9% | `report.register_test` |  |
| `first.airline.AS.model` | 7.8% | `report.register_test` | 6,493 groups |
| `first.airline.B6.last_month` | 10.4% | `report.register_test` |  |
| `first.airline.B6.model` | 9.7% | `report.register_test` | 3,838 groups |
| `first.airline.DL.last_month` | 7.8% | `report.register_test` |  |
| `first.airline.DL.model` | 7.2% | `report.register_test` | 13,694 groups |
| `first.airline.F9.last_month` | 15.8% | `report.register_test` |  |
| `first.airline.F9.model` | 14.9% | `report.register_test` | 5,540 groups |
| `first.airline.G4.last_month` | 22.1% | `report.register_test` |  |
| `first.airline.G4.model` | 19.9% | `report.register_test` | 7,570 groups |
| `first.airline.MX.last_month` | 14.9% | `report.register_test` |  |
| `first.airline.MX.model` | 12.9% | `report.register_test` | 4,559 groups |
| `first.airline.NK.last_month` | 17.1% | `report.register_test` |  |
| `first.airline.NK.model` | 16.4% | `report.register_test` | 1,305 groups |
| `first.airline.SY.last_month` | 12.5% | `report.register_test` |  |
| `first.airline.SY.model` | 11.3% | `report.register_test` | 906 groups |
| `first.airline.UA.last_month` | 7.7% | `report.register_test` |  |
| `first.airline.UA.model` | 7.2% | `report.register_test` | 11,904 groups |
| `first.airline.WN.last_month` | 8.2% | `report.register_test` |  |
| `first.airline.WN.model` | 7.1% | `report.register_test` | 16,508 groups |
| `first.airline.XP.last_month` | 16.7% | `report.register_test` |  |
| `first.airline.XP.model` | 13.6% | `report.register_test` | 1,016 groups |
| `first.decision.adds` | yes | `grade.decide` | whether the model beat both simple rules |
| `first.decision.check.airline_months` | 250 | `grade.decide` |  |
| `first.decision.check.gap` | 0.59 points | `grade.decide` | how much smaller the model's miss is |
| `first.decision.check.interval` | 0.41 to 0.78 points | `grade.decide` | 95% interval over 250 airline-months |
| `first.decision.last_month.airline_months` | 250 | `grade.decide` |  |
| `first.decision.last_month.gap` | 0.84 points | `grade.decide` | how much smaller the model's miss is |
| `first.decision.last_month.interval` | 0.57 to 1.14 points | `grade.decide` | 95% interval over 250 airline-months |
| `first.decision.months_won` | 8 of 9 | `report.register_test` | test months where the model's miss was smaller than last month's fare gave |
| `first.decision.moved.airline_months` | 59 | `grade.decide` |  |
| `first.decision.moved.gap` | 0.44 points | `grade.decide` | how much smaller the model's miss is |
| `first.decision.moved.interval` | 0.17 to 0.73 points | `grade.decide` | 95% interval over 59 airline-months |
| `first.months.last_month.interval` | 0.21 to 1.45 points | `grade.by_month` | 95% interval with each of the 9 months as one observation |
| `first.months.last_month.lead` | 0.83 points | `grade.by_month` | the model's lead over last month's fare, every month counting the same |
| `first.months.moved.202608` | 0.14 points | `grade.by_month` | the model's lead over the moved fare in one month |
| `first.months.moved.202609` | 0.76 points | `grade.by_month` | the model's lead over the moved fare in one month |
| `first.ranges.202601` | 66% | `grade.held` |  |
| `first.ranges.202602` | 80% | `grade.held` |  |
| `first.ranges.202603` | 73% | `grade.held` |  |
| `first.ranges.202604` | 81% | `grade.held` |  |
| `first.ranges.202605` | 85% | `grade.held` |  |
| `first.ranges.202606` | 86% | `grade.held` |  |
| `first.ranges.202607` | 93% | `grade.held` |  |
| `first.ranges.202608` | 90% | `grade.held` |  |
| `first.ranges.202609` | 87% | `grade.held` |  |
| `first.ranges.best` | 93% | `grade.held` |  |
| `first.ranges.held` | 83% | `grade.held` | made to hold 80% |
| `first.ranges.worst` | 66% | `grade.held` |  |
| `first.scores.last_month.dollars` | $20.53 | `grade.other_scores` | average miss in dollars |
| `first.scores.last_month.within10` | 66% | `grade.other_scores` | passengers in groups called within 10% |
| `first.scores.level` | 3.9% | `report.register_test` | how far off the model's average over all tickets was in a typical test month, either way |
| `first.scores.level_recent` | 1.2% | `report.register_test` | the furthest off it was in July, August and September 2026 |
| `first.scores.regression.dollars` | $18.93 | `grade.other_scores` | average miss in dollars |
| `first.scores.regression.within10` | 69% | `grade.other_scores` | passengers in groups called within 10% |
| `first.scores.unavoidable` | 1.1% | `grade.unavoidable` | the miss a perfect forecast would still have, because each average is a sample |
| `first.test.202509.airline_part` | 8.78% | `report.register_test` |  |
| `first.test.202509.blend` | 8.45% | `report.register_test` |  |
| `first.test.202509.groups` | 10,138 | `report.register_test` |  |
| `first.test.202509.last_month` | 8.67% | `report.register_test` |  |
| `first.test.202509.regression` | 8.47% | `report.register_test` |  |
| `first.test.202509.signed` | +2.5% | `report.register_test` | average signed miss of the model. Plus means it called fares too high |
| `first.test.202509.steady` | 8.66% | `report.register_test` |  |
| `first.test.202509.trees` | 8.46% | `report.register_test` |  |
| `first.test.202510.airline_part` | 8.01% | `report.register_test` |  |
| `first.test.202510.blend` | 7.77% | `report.register_test` |  |
| `first.test.202510.groups` | 9,767 | `report.register_test` |  |
| `first.test.202510.last_month` | 8.82% | `report.register_test` |  |
| `first.test.202510.regression` | 7.71% | `report.register_test` |  |
| `first.test.202510.signed` | -1.7% | `report.register_test` | average signed miss of the model. Plus means it called fares too high |
| `first.test.202510.steady` | 8.79% | `report.register_test` |  |
| `first.test.202510.trees` | 7.91% | `report.register_test` |  |
| `first.test.202511.airline_part` | 11.66% | `report.register_test` |  |
| `first.test.202511.blend` | 11.22% | `report.register_test` |  |
| `first.test.202511.groups` | 10,367 | `report.register_test` |  |
| `first.test.202511.last_month` | 11.07% | `report.register_test` |  |
| `first.test.202511.regression` | 11.19% | `report.register_test` |  |
| `first.test.202511.signed` | -8.9% | `report.register_test` | average signed miss of the model. Plus means it called fares too high |
| `first.test.202511.steady` | 11.04% | `report.register_test` |  |
| `first.test.202511.trees` | 11.29% | `report.register_test` |  |
| `first.test.202512.airline_part` | 8.15% | `report.register_test` |  |
| `first.test.202512.blend` | 7.92% | `report.register_test` |  |
| `first.test.202512.groups` | 10,251 | `report.register_test` |  |
| `first.test.202512.last_month` | 8.21% | `report.register_test` |  |
| `first.test.202512.regression` | 7.89% | `report.register_test` |  |
| `first.test.202512.signed` | -1.0% | `report.register_test` | average signed miss of the model. Plus means it called fares too high |
| `first.test.202512.steady` | 8.21% | `report.register_test` |  |
| `first.test.202512.trees` | 8.03% | `report.register_test` |  |
| `first.test.202601.airline_part` | 14.17% | `report.register_test` |  |
| `first.test.202601.blend` | 13.96% | `report.register_test` |  |
| `first.test.202601.groups` | 10,006 | `report.register_test` |  |
| `first.test.202601.last_month` | 14.19% | `report.register_test` |  |
| `first.test.202601.regression` | 14.10% | `report.register_test` |  |
| `first.test.202601.signed` | +11.1% | `report.register_test` | average signed miss of the model. Plus means it called fares too high |
| `first.test.202601.steady` | 14.09% | `report.register_test` |  |
| `first.test.202601.trees` | 13.91% | `report.register_test` |  |
| `first.test.202602.airline_part` | 10.33% | `report.register_test` |  |
| `first.test.202602.blend` | 9.88% | `report.register_test` |  |
| `first.test.202602.groups` | 8,943 | `report.register_test` |  |
| `first.test.202602.last_month` | 10.46% | `report.register_test` |  |
| `first.test.202602.regression` | 9.85% | `report.register_test` |  |
| `first.test.202602.signed` | -2.6% | `report.register_test` | average signed miss of the model. Plus means it called fares too high |
| `first.test.202602.steady` | 10.37% | `report.register_test` |  |
| `first.test.202602.trees` | 9.99% | `report.register_test` |  |
| `first.test.202603.airline_part` | 11.26% | `report.register_test` |  |
| `first.test.202603.blend` | 10.56% | `report.register_test` |  |
| `first.test.202603.groups` | 9,382 | `report.register_test` |  |
| `first.test.202603.last_month` | 12.21% | `report.register_test` |  |
| `first.test.202603.regression` | 10.46% | `report.register_test` |  |
| `first.test.202603.signed` | -7.2% | `report.register_test` | average signed miss of the model. Plus means it called fares too high |
| `first.test.202603.steady` | 12.12% | `report.register_test` |  |
| `first.test.202603.trees` | 10.77% | `report.register_test` |  |
| `first.test.202604.airline_part` | 10.39% | `report.register_test` |  |
| `first.test.202604.blend` | 9.96% | `report.register_test` |  |
| `first.test.202604.groups` | 9,801 | `report.register_test` |  |
| `first.test.202604.last_month` | 10.02% | `report.register_test` |  |
| `first.test.202604.regression` | 10.07% | `report.register_test` |  |
| `first.test.202604.signed` | +4.4% | `report.register_test` | average signed miss of the model. Plus means it called fares too high |
| `first.test.202604.steady` | 9.92% | `report.register_test` |  |
| `first.test.202604.trees` | 9.96% | `report.register_test` |  |
| `first.test.202605.airline_part` | 9.79% | `report.register_test` |  |
| `first.test.202605.blend` | 8.91% | `report.register_test` |  |
| `first.test.202605.groups` | 9,554 | `report.register_test` |  |
| `first.test.202605.last_month` | 9.82% | `report.register_test` |  |
| `first.test.202605.regression` | 8.84% | `report.register_test` |  |
| `first.test.202605.signed` | +3.4% | `report.register_test` | average signed miss of the model. Plus means it called fares too high |
| `first.test.202605.steady` | 9.75% | `report.register_test` |  |
| `first.test.202605.trees` | 9.13% | `report.register_test` |  |
| `first.test.202606.airline_part` | 8.56% | `report.register_test` |  |
| `first.test.202606.blend` | 8.29% | `report.register_test` |  |
| `first.test.202606.groups` | 9,970 | `report.register_test` |  |
| `first.test.202606.last_month` | 9.06% | `report.register_test` |  |
| `first.test.202606.regression` | 8.34% | `report.register_test` |  |
| `first.test.202606.signed` | -4.6% | `report.register_test` | average signed miss of the model. Plus means it called fares too high |
| `first.test.202606.steady` | 9.05% | `report.register_test` |  |
| `first.test.202606.trees` | 8.36% | `report.register_test` |  |
| `first.test.202607.airline_part` | 5.95% | `report.register_test` |  |
| `first.test.202607.blend` | 5.79% | `report.register_test` |  |
| `first.test.202607.groups` | 10,775 | `report.register_test` |  |
| `first.test.202607.last_month` | 6.06% | `report.register_test` |  |
| `first.test.202607.regression` | 5.87% | `report.register_test` |  |
| `first.test.202607.signed` | +0.2% | `report.register_test` | average signed miss of the model. Plus means it called fares too high |
| `first.test.202607.steady` | 6.05% | `report.register_test` |  |
| `first.test.202607.trees` | 5.80% | `report.register_test` |  |
| `first.test.202608.airline_part` | 6.59% | `report.register_test` |  |
| `first.test.202608.blend` | 6.33% | `report.register_test` |  |
| `first.test.202608.groups` | 10,789 | `report.register_test` |  |
| `first.test.202608.last_month` | 8.88% | `report.register_test` |  |
| `first.test.202608.moved` | 6.59% | `report.register_test` |  |
| `first.test.202608.regression` | 6.45% | `report.register_test` |  |
| `first.test.202608.signed` | +1.2% | `report.register_test` | average signed miss of the model. Plus means it called fares too high |
| `first.test.202608.steady` | 8.87% | `report.register_test` |  |
| `first.test.202608.trees` | 6.32% | `report.register_test` |  |
| `first.test.202609.airline_part` | 7.41% | `report.register_test` |  |
| `first.test.202609.blend` | 6.73% | `report.register_test` |  |
| `first.test.202609.groups` | 9,795 | `report.register_test` |  |
| `first.test.202609.last_month` | 7.53% | `report.register_test` |  |
| `first.test.202609.moved` | 7.55% | `report.register_test` |  |
| `first.test.202609.regression` | 6.79% | `report.register_test` |  |
| `first.test.202609.signed` | -0.8% | `report.register_test` | average signed miss of the model. Plus means it called fares too high |
| `first.test.202609.steady` | 7.51% | `report.register_test` |  |
| `first.test.202609.trees` | 6.80% | `report.register_test` |  |
| `first.test.all.airline_part` | 9.28% | `report.register_test` | January to September 2026 |
| `first.test.all.blend` | 8.82% | `report.register_test` | January to September 2026 |
| `first.test.all.groups` | 89,015 | `report.register_test` |  |
| `first.test.all.last_month` | 9.70% | `report.register_test` | January to September 2026 |
| `first.test.all.regression` | 8.86% | `report.register_test` | January to September 2026 |
| `first.test.all.steady` | 9.65% | `report.register_test` | January to September 2026 |
| `first.test.all.trees` | 8.90% | `report.register_test` | January to September 2026 |
| `first.test.second.airline_part` | 6.99% | `report.register_test` | August and September 2026 |
| `first.test.second.blend` | 6.52% | `report.register_test` | August and September 2026 |
| `first.test.second.last_month` | 8.22% | `report.register_test` | August and September 2026 |
| `first.test.second.moved` | 7.06% | `report.register_test` | August and September 2026 |
| `first.test.second.regression` | 6.62% | `report.register_test` | August and September 2026 |
| `first.test.second.steady` | 8.21% | `report.register_test` | August and September 2026 |
| `first.test.second.trees` | 6.55% | `report.register_test` | August and September 2026 |

## forecast

| Key | Shown as | Made by | Note |
|---|---|---|---|
| `forecast.2026-10-clean.airlines` | 27 | `saved.write` |  |
| `forecast.2026-10-clean.all.change` | +3.6% | `saved.write` |  |
| `forecast.2026-10-clean.all.fare` | $274 | `saved.write` | weighted by last month's passengers |
| `forecast.2026-10-clean.all.last_month` | $265 | `saved.write` | weighted by last month's passengers |
| `forecast.2026-10-clean.early.change` | +1.2% | `saved.write` |  |
| `forecast.2026-10-clean.early.fare` | $236 | `saved.write` | weighted by last month's passengers |
| `forecast.2026-10-clean.early.last_month` | $233 | `saved.write` | weighted by last month's passengers |
| `forecast.2026-10-clean.frontier_late` | $158 | `saved.write` | Frontier, bought 0 to 21 days ahead |
| `forecast.2026-10-clean.groups` | 9,707 | `saved.write` | one airline, one route, one booking window |
| `forecast.2026-10-clean.late.change` | +3.0% | `saved.write` |  |
| `forecast.2026-10-clean.late.fare` | $326 | `saved.write` | weighted by last month's passengers |
| `forecast.2026-10-clean.late.last_month` | $316 | `saved.write` | weighted by last month's passengers |
| `forecast.2026-10-clean.method` | regression | `saved.write` |  |
| `forecast.2026-10-clean.middle.change` | +5.0% | `saved.write` |  |
| `forecast.2026-10-clean.middle.fare` | $226 | `saved.write` | weighted by last month's passengers |
| `forecast.2026-10-clean.middle.last_month` | $215 | `saved.write` | weighted by last month's passengers |
| `forecast.2026-10-clean.routes` | 2,904 | `saved.write` | airport pairs |
| `forecast.2026-10-clean.saved_at` | 2026-12-28T20:05:38-06:00 | `saved.write` |  |
| `forecast.2026-10-clean.sha256` | cd869b88f31588d2ea4a8b8bf67a8c2c2d667096ce8ad98d1c737b8593a982f5 | `saved.write` |  |
| `forecast.2026-10.airlines` | 27 | `saved.write` |  |
| `forecast.2026-10.all.change` | +3.6% | `saved.write` |  |
| `forecast.2026-10.all.fare` | $272 | `saved.write` | weighted by last month's passengers |
| `forecast.2026-10.all.last_month` | $262 | `saved.write` | weighted by last month's passengers |
| `forecast.2026-10.early.change` | +1.3% | `saved.write` |  |
| `forecast.2026-10.early.fare` | $236 | `saved.write` | weighted by last month's passengers |
| `forecast.2026-10.early.last_month` | $233 | `saved.write` | weighted by last month's passengers |
| `forecast.2026-10.frontier_late` | $131 | `saved.write` | Frontier, bought 0 to 21 days ahead |
| `forecast.2026-10.groups` | 9,712 | `saved.write` | one airline, one route, one booking window |
| `forecast.2026-10.late.change` | +3.0% | `saved.write` |  |
| `forecast.2026-10.late.fare` | $320 | `saved.write` | weighted by last month's passengers |
| `forecast.2026-10.late.last_month` | $310 | `saved.write` | weighted by last month's passengers |
| `forecast.2026-10.method` | regression | `saved.write` |  |
| `forecast.2026-10.middle.change` | +5.0% | `saved.write` |  |
| `forecast.2026-10.middle.fare` | $225 | `saved.write` | weighted by last month's passengers |
| `forecast.2026-10.middle.last_month` | $215 | `saved.write` | weighted by last month's passengers |
| `forecast.2026-10.routes` | 2,904 | `saved.write` | airport pairs |
| `forecast.2026-10.saved_at` | 2026-12-28T18:29:25-06:00 | `saved.write` |  |
| `forecast.2026-10.sha256` | 7c6bf9cba09ff9cc87b249212e318581f31ea39f4019ab5050d6930d425cb61e | `saved.write` |  |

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
| `late.kind.one_way` | 55% | `windows.gap` | late fares against middle ones at those airlines, on this kind of ticket alone. 49,861 routes and months |
| `late.kind.round_trip` | 41% | `windows.gap` | late fares against middle ones at those airlines, on this kind of ticket alone. 53,714 routes and months |
| `late.others` | 11 | `report.register_windows` | airlines other than Allegiant |
| `late.others_high` | 70% | `report.register_windows` | the largest |
| `late.others_low` | 28% | `report.register_windows` | the smallest of their gaps |

## monthly

| Key | Shown as | Made by | Note |
|---|---|---|---|
| `monthly.202507.all` | $212 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202507.early` | $219 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202507.late` | $240 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202507.middle` | $177 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202508.all` | $207 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202508.early` | $203 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202508.late` | $245 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202508.middle` | $165 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202509.all` | $212 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202509.early` | $195 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202509.late` | $253 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202509.middle` | $168 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202510.all` | $217 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202510.early` | $191 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202510.late` | $256 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202510.middle` | $180 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202511.all` | $230 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202511.early` | $220 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202511.late` | $260 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202511.middle` | $201 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202512.all` | $237 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202512.early` | $249 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202512.late` | $264 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202512.middle` | $207 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202601.all` | $229 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202601.early` | $226 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202601.late` | $265 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202601.middle` | $180 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202602.all` | $237 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202602.early` | $236 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202602.late` | $273 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202602.middle` | $193 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202603.all` | $256 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202603.early` | $261 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202603.late` | $289 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202603.middle` | $218 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202604.all` | $249 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202604.early` | $242 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202604.late` | $288 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202604.middle` | $213 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202605.all` | $252 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202605.early` | $228 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202605.late` | $294 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202605.middle` | $211 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202606.all` | $267 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202606.early` | $258 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202606.late` | $301 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202606.middle` | $232 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202607.all` | $262 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202607.early` | $251 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202607.late` | $295 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202607.middle` | $225 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202608.all` | $258 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202608.early` | $235 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202608.late` | $302 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202608.middle` | $209 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202609.all` | $265 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202609.early` | $233 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202609.late` | $316 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |
| `monthly.202609.middle` | $215 | `sitedata.by_month` | average fare each way, over groups with at least 100 sampled passengers |

## near_zero

| Key | Shown as | Made by | Note |
|---|---|---|---|
| `near_zero.AA.all` | 1,226 | `report.register_near_zero` | American |
| `near_zero.AA.new` | 28 | `report.register_near_zero` | American, above nothing and under $1 |
| `near_zero.AS.all` | 10,205 | `report.register_near_zero` | Alaska |
| `near_zero.AS.new` | 4,101 | `report.register_near_zero` | Alaska, above nothing and under $1 |
| `near_zero.B6.all` | 23,695 | `report.register_near_zero` | JetBlue |
| `near_zero.B6.new` | 467 | `report.register_near_zero` | JetBlue, above nothing and under $1 |
| `near_zero.DL.all` | 274,552 | `report.register_near_zero` | Delta |
| `near_zero.DL.last_month` | 18,674 | `report.register_near_zero` | Delta in 202609. Nearly all are round trips that paid every flat tax |
| `near_zero.DL.new` | 2 | `report.register_near_zero` | Delta, above nothing and under $1 |
| `near_zero.F9.all` | 570,143 | `report.register_near_zero` | Frontier |
| `near_zero.F9.new` | 569,173 | `report.register_near_zero` | Frontier, above nothing and under $1 |
| `near_zero.G4.all` | 22,825 | `report.register_near_zero` | Allegiant |
| `near_zero.G4.new` | 22,825 | `report.register_near_zero` | Allegiant, above nothing and under $1 |
| `near_zero.MX.all` | 437 | `report.register_near_zero` | Breeze |
| `near_zero.MX.new` | 437 | `report.register_near_zero` | Breeze, above nothing and under $1 |
| `near_zero.NK.all` | 4,464 | `report.register_near_zero` | Spirit |
| `near_zero.NK.new` | 4,455 | `report.register_near_zero` | Spirit, above nothing and under $1 |
| `near_zero.UA.all` | 2,795 | `report.register_near_zero` | United |
| `near_zero.UA.new` | 644 | `report.register_near_zero` | United, above nothing and under $1 |
| `near_zero.WN.all` | 46,596 | `report.register_near_zero` | Southwest |
| `near_zero.WN.new` | 33 | `report.register_near_zero` | Southwest, above nothing and under $1 |
| `near_zero.XP.all` | 1,626 | `report.register_near_zero` | Avelo |
| `near_zero.XP.new` | 915 | `report.register_near_zero` | Avelo, above nothing and under $1 |
| `near_zero.exactly_zero` | 355,716 | `report.register_near_zero` | the airline's own part is nothing. The first table leaves these out too |
| `near_zero.frontier_late_fare_with` | $131 | `report.register_near_zero` |  |
| `near_zero.frontier_late_fare_without` | $159 | `report.register_near_zero` |  |
| `near_zero.frontier_late_share` | 20% | `report.register_near_zero` | of Frontier's late tickets in 202609 |
| `near_zero.new` | 603,124 | `report.register_near_zero` | above nothing and under $1. Only the clean table leaves these out |
| `near_zero.tickets` | 958,840 | `report.register_near_zero` | the airline's own part is under $1 each way, and the whole price is $15 or more |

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

## planner

| Key | Shown as | Made by | Note |
|---|---|---|---|
| `planner.AA.drop` | 1.9% | `planner.routes_needed` | fewer passengers expected from a $5 higher price, on an average fare of $292 |
| `planner.AA.fare.month` | 7% | `planner.spreads` | typical change in one month between the airline's routes, beyond its average change |
| `planner.AA.passengers.month` | 24% | `planner.spreads` | typical change in one month between the airline's routes, beyond its average change |
| `planner.AA.revenue.month` | 24% | `planner.spreads` | typical change in one month between the airline's routes, beyond its average change |
| `planner.AA.routes` | 845 | `planner.routes_needed` | routes with at least 100 sampled passengers in a month, July to September 2026 |
| `planner.AA.split` | 5,862 | `planner.routes_needed` | routes for a plain split, 12 weeks before and 12 during |
| `planner.AA.switch` | 188 | `planner.routes_needed` | routes for a switchback over 12 weeks |
| `planner.AS.drop` | 2.2% | `planner.routes_needed` | fewer passengers expected from a $5 higher price, on an average fare of $252 |
| `planner.AS.fare.month` | 8% | `planner.spreads` | typical change in one month between the airline's routes, beyond its average change |
| `planner.AS.passengers.month` | 26% | `planner.spreads` | typical change in one month between the airline's routes, beyond its average change |
| `planner.AS.revenue.month` | 26% | `planner.spreads` | typical change in one month between the airline's routes, beyond its average change |
| `planner.AS.routes` | 299 | `planner.routes_needed` | routes with at least 100 sampled passengers in a month, July to September 2026 |
| `planner.AS.split` | 4,980 | `planner.routes_needed` | routes for a plain split, 12 weeks before and 12 during |
| `planner.AS.switch` | 152 | `planner.routes_needed` | routes for a switchback over 12 weeks |
| `planner.B6.drop` | 2.4% | `planner.routes_needed` | fewer passengers expected from a $5 higher price, on an average fare of $231 |
| `planner.B6.fare.month` | 11% | `planner.spreads` | typical change in one month between the airline's routes, beyond its average change |
| `planner.B6.passengers.month` | 35% | `planner.spreads` | typical change in one month between the airline's routes, beyond its average change |
| `planner.B6.revenue.month` | 38% | `planner.spreads` | typical change in one month between the airline's routes, beyond its average change |
| `planner.B6.routes` | 179 | `planner.routes_needed` | routes with at least 100 sampled passengers in a month, July to September 2026 |
| `planner.B6.split` | 6,192 | `planner.routes_needed` | routes for a plain split, 12 weeks before and 12 during |
| `planner.B6.switch` | 246 | `planner.routes_needed` | routes for a switchback over 12 weeks |
| `planner.DL.drop` | 1.8% | `planner.routes_needed` | fewer passengers expected from a $5 higher price, on an average fare of $312 |
| `planner.DL.fare.month` | 7% | `planner.spreads` | typical change in one month between the airline's routes, beyond its average change |
| `planner.DL.passengers.month` | 21% | `planner.spreads` | typical change in one month between the airline's routes, beyond its average change |
| `planner.DL.revenue.month` | 22% | `planner.spreads` | typical change in one month between the airline's routes, beyond its average change |
| `planner.DL.routes` | 694 | `planner.routes_needed` | routes with at least 100 sampled passengers in a month, July to September 2026 |
| `planner.DL.split` | 5,148 | `planner.routes_needed` | routes for a plain split, 12 weeks before and 12 during |
| `planner.DL.switch` | 158 | `planner.routes_needed` | routes for a switchback over 12 weeks |
| `planner.F9.drop` | 4.3% | `planner.routes_needed` | fewer passengers expected from a $5 higher price, on an average fare of $124 |
| `planner.F9.fare.month` | 15% | `planner.spreads` | typical change in one month between the airline's routes, beyond its average change |
| `planner.F9.passengers.month` | 41% | `planner.spreads` | typical change in one month between the airline's routes, beyond its average change |
| `planner.F9.revenue.month` | 43% | `planner.spreads` | typical change in one month between the airline's routes, beyond its average change |
| `planner.F9.routes` | 274 | `planner.routes_needed` | routes with at least 100 sampled passengers in a month, July to September 2026 |
| `planner.F9.split` | 2,414 | `planner.routes_needed` | routes for a plain split, 12 weeks before and 12 during |
| `planner.F9.switch` | 102 | `planner.routes_needed` | routes for a switchback over 12 weeks |
| `planner.G4.drop` | 5.4% | `planner.routes_needed` | fewer passengers expected from a $5 higher price, on an average fare of $93 |
| `planner.G4.fare.month` | 18% | `planner.spreads` | typical change in one month between the airline's routes, beyond its average change |
| `planner.G4.passengers.month` | 30% | `planner.spreads` | typical change in one month between the airline's routes, beyond its average change |
| `planner.G4.revenue.month` | 36% | `planner.spreads` | typical change in one month between the airline's routes, beyond its average change |
| `planner.G4.routes` | 497 | `planner.routes_needed` | routes with at least 100 sampled passengers in a month, July to September 2026 |
| `planner.G4.split` | 810 | `planner.routes_needed` | routes for a plain split, 12 weeks before and 12 during |
| `planner.G4.switch` | 32 | `planner.routes_needed` | routes for a switchback over 12 weeks |
| `planner.MX.drop` | 4.3% | `planner.routes_needed` | fewer passengers expected from a $5 higher price, on an average fare of $128 |
| `planner.MX.fare.month` | 14% | `planner.spreads` | typical change in one month between the airline's routes, beyond its average change |
| `planner.MX.passengers.month` | 23% | `planner.spreads` | typical change in one month between the airline's routes, beyond its average change |
| `planner.MX.revenue.month` | 28% | `planner.spreads` | typical change in one month between the airline's routes, beyond its average change |
| `planner.MX.routes` | 285 | `planner.routes_needed` | routes with at least 100 sampled passengers in a month, July to September 2026 |
| `planner.MX.split` | 982 | `planner.routes_needed` | routes for a plain split, 12 weeks before and 12 during |
| `planner.MX.switch` | 30 | `planner.routes_needed` | routes for a switchback over 12 weeks |
| `planner.SY.drop` | 3.5% | `planner.routes_needed` | fewer passengers expected from a $5 higher price, on an average fare of $166 |
| `planner.SY.fare.month` | 11% | `planner.spreads` | typical change in one month between the airline's routes, beyond its average change |
| `planner.SY.passengers.month` | 59% | `planner.spreads` | typical change in one month between the airline's routes, beyond its average change |
| `planner.SY.revenue.month` | 62% | `planner.spreads` | typical change in one month between the airline's routes, beyond its average change |
| `planner.SY.routes` | 60 | `planner.routes_needed` | routes with at least 100 sampled passengers in a month, July to September 2026 |
| `planner.SY.split` | 15,862 | `planner.routes_needed` | routes for a plain split, 12 weeks before and 12 during |
| `planner.SY.switch` | 298 | `planner.routes_needed` | routes for a switchback over 12 weeks |
| `planner.UA.drop` | 1.8% | `planner.routes_needed` | fewer passengers expected from a $5 higher price, on an average fare of $297 |
| `planner.UA.fare.month` | 7% | `planner.spreads` | typical change in one month between the airline's routes, beyond its average change |
| `planner.UA.passengers.month` | 24% | `planner.spreads` | typical change in one month between the airline's routes, beyond its average change |
| `planner.UA.revenue.month` | 25% | `planner.spreads` | typical change in one month between the airline's routes, beyond its average change |
| `planner.UA.routes` | 653 | `planner.routes_needed` | routes with at least 100 sampled passengers in a month, July to September 2026 |
| `planner.UA.split` | 7,052 | `planner.routes_needed` | routes for a plain split, 12 weeks before and 12 during |
| `planner.UA.switch` | 208 | `planner.routes_needed` | routes for a switchback over 12 weeks |
| `planner.WN.drop` | 2.4% | `planner.routes_needed` | fewer passengers expected from a $5 higher price, on an average fare of $234 |
| `planner.WN.fare.month` | 8% | `planner.spreads` | typical change in one month between the airline's routes, beyond its average change |
| `planner.WN.passengers.month` | 27% | `planner.spreads` | typical change in one month between the airline's routes, beyond its average change |
| `planner.WN.revenue.month` | 27% | `planner.spreads` | typical change in one month between the airline's routes, beyond its average change |
| `planner.WN.routes` | 813 | `planner.routes_needed` | routes with at least 100 sampled passengers in a month, July to September 2026 |
| `planner.WN.split` | 4,694 | `planner.routes_needed` | routes for a plain split, 12 weeks before and 12 during |
| `planner.WN.switch` | 142 | `planner.routes_needed` | routes for a switchback over 12 weeks |
| `planner.XP.drop` | 5.5% | `planner.routes_needed` | fewer passengers expected from a $5 higher price, on an average fare of $100 |
| `planner.XP.fare.month` | 13% | `planner.spreads` | typical change in one month between the airline's routes, beyond its average change |
| `planner.XP.passengers.month` | 30% | `planner.spreads` | typical change in one month between the airline's routes, beyond its average change |
| `planner.XP.revenue.month` | 33% | `planner.spreads` | typical change in one month between the airline's routes, beyond its average change |
| `planner.XP.routes` | 51 | `planner.routes_needed` | routes with at least 100 sampled passengers in a month, July to September 2026 |
| `planner.XP.split` | 820 | `planner.routes_needed` | routes for a plain split, 12 weeks before and 12 during |
| `planner.XP.switch` | 34 | `planner.routes_needed` | routes for a switchback over 12 weeks |
| `planner.airlines` | 11 | `planner.routes_needed` | airlines in the planner |
| `planner.split_possible` | 0 | `planner.routes_needed` | of those, with enough routes for the plain split |
| `planner.switch_possible` | 9 | `planner.routes_needed` | of those, with enough routes for the switchback |

## rehearsal

| Key | Shown as | Made by | Note |
|---|---|---|---|
| `rehearsal.202609.clean.graded` | 9,787 | `grading.score` | of 10,286 forecasts |
| `rehearsal.202609.clean.last_month` | 7.53% | `grading.score` | 202609 forecast from what was public the day before, graded on 9,787 groups |
| `rehearsal.202609.clean.model` | 6.81% | `grading.score` | 202609 forecast from what was public the day before, graded on 9,787 groups |
| `rehearsal.202609.clean.moved` | 7.56% | `grading.score` | 202609 forecast from what was public the day before, graded on 9,787 groups |
| `rehearsal.202609.first.graded` | 9,795 | `grading.score` | of 10,293 forecasts |
| `rehearsal.202609.first.last_month` | 7.53% | `grading.score` | 202609 forecast from what was public the day before, graded on 9,795 groups |
| `rehearsal.202609.first.model` | 6.79% | `grading.score` | 202609 forecast from what was public the day before, graded on 9,795 groups |
| `rehearsal.202609.first.moved` | 7.55% | `grading.score` | 202609 forecast from what was public the day before, graded on 9,795 groups |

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
| `review.AS.first.route` | Honolulu to Pago Pago, American Samoa | `normal.review` | Alaska, HNL and PPG |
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
| `review.dollars.1.airline` | Delta | `normal.review` |  |
| `review.dollars.1.dollars` | +$16.9 million | `normal.review` | estimated, July to September 2026 |
| `review.dollars.1.fare` | $549 | `normal.review` |  |
| `review.dollars.1.gap` | +26% | `normal.review` |  |
| `review.dollars.1.normal` | $434 | `normal.review` |  |
| `review.dollars.1.route` | New York JFK to Los Angeles | `normal.review` | JFK and LAX |
| `review.dollars.2.airline` | American | `normal.review` |  |
| `review.dollars.2.dollars` | +$15.1 million | `normal.review` | estimated, July to September 2026 |
| `review.dollars.2.fare` | $562 | `normal.review` |  |
| `review.dollars.2.gap` | +45% | `normal.review` |  |
| `review.dollars.2.normal` | $387 | `normal.review` |  |
| `review.dollars.2.route` | New York JFK to Los Angeles | `normal.review` | JFK and LAX |
| `review.dollars.3.airline` | United | `normal.review` |  |
| `review.dollars.3.dollars` | +$13.5 million | `normal.review` | estimated, July to September 2026 |
| `review.dollars.3.fare` | $519 | `normal.review` |  |
| `review.dollars.3.gap` | +17% | `normal.review` |  |
| `review.dollars.3.normal` | $442 | `normal.review` |  |
| `review.dollars.3.route` | Newark to San Francisco | `normal.review` | EWR and SFO |
| `review.dollars.4.airline` | Delta | `normal.review` |  |
| `review.dollars.4.dollars` | +$11.8 million | `normal.review` | estimated, July to September 2026 |
| `review.dollars.4.fare` | $541 | `normal.review` |  |
| `review.dollars.4.gap` | +28% | `normal.review` |  |
| `review.dollars.4.normal` | $424 | `normal.review` |  |
| `review.dollars.4.route` | New York JFK to San Francisco | `normal.review` | JFK and SFO |
| `review.dollars.5.airline` | American | `normal.review` |  |
| `review.dollars.5.dollars` | +$8.1 million | `normal.review` | estimated, July to September 2026 |
| `review.dollars.5.fare` | $562 | `normal.review` |  |
| `review.dollars.5.gap` | +49% | `normal.review` |  |
| `review.dollars.5.normal` | $377 | `normal.review` |  |
| `review.dollars.5.route` | New York JFK to San Francisco | `normal.review` | JFK and SFO |
| `review.listed` | 275 | `normal.review` |  |
| `review.no_year_ago` | 69 | `report.register_normal` | listed routes with too few passengers a year earlier, or none |
| `review.same_side` | 89% | `report.register_normal` | listed routes on the same side of normal in the same months of 2025, of those with a number then |
| `review.top_dollars` | 100 | `report.register_normal` | routes furthest from normal in dollars, over every airline |
| `review.top_dollars_marked` | 16 | `report.register_normal` | of those, also on the percentage list |

## rivals

| Key | Shown as | Made by | Note |
|---|---|---|---|
| `rivals.count.entry.new` | 348 | `rivals.find_events` | October 2025 to July 2026, before routes with too few passengers drop out |
| `rivals.count.entry.seasonal` | 672 | `rivals.find_events` | October 2025 to July 2026, before routes with too few passengers drop out |
| `rivals.count.exit.lasting` | 468 | `rivals.find_events` | October 2025 to July 2026, before routes with too few passengers drop out |
| `rivals.count.exit.seasonal` | 321 | `rivals.find_events` | October 2025 to July 2026, before routes with too few passengers drop out |
| `rivals.entry.early` | +3.8% | `rivals.average` | beyond the comparison routes. 144 rows on 107 routes, against 1,408 |
| `rivals.entry.early.clear` | yes | `rivals.average` | the interval leaves out zero |
| `rivals.entry.early.earlier` | -0.5% | `rivals.average` | the same gap before the change. 65 rows on 51 routes, against 812 |
| `rivals.entry.early.earlier.interval` | -3.7% to +2.6% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.entry.early.earlier.routes` | 51 | `rivals.average` | routes this check could use |
| `rivals.entry.early.earlier.together` | yes | `rivals.average` | the groups moved together before the change |
| `rivals.entry.early.interval` | +0.8% to +6.7% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.entry.early.routes` | 107 | `rivals.average` | routes that changed |
| `rivals.entry.late` | -0.9% | `rivals.average` | beyond the comparison routes. 258 rows on 186 routes, against 2,737 |
| `rivals.entry.late.clear` | no | `rivals.average` | the interval leaves out zero |
| `rivals.entry.late.earlier` | +0.2% | `rivals.average` | the same gap before the change. 154 rows on 118 routes, against 2,367 |
| `rivals.entry.late.earlier.interval` | -1.6% to +1.8% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.entry.late.earlier.routes` | 118 | `rivals.average` | routes this check could use |
| `rivals.entry.late.earlier.together` | yes | `rivals.average` | the groups moved together before the change |
| `rivals.entry.late.interval` | -3.0% to +1.6% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.entry.late.routes` | 186 | `rivals.average` | routes that changed |
| `rivals.entry.middle` | +0.4% | `rivals.average` | beyond the comparison routes. 255 rows on 184 routes, against 2,656 |
| `rivals.entry.middle.clear` | no | `rivals.average` | the interval leaves out zero |
| `rivals.entry.middle.earlier` | -0.9% | `rivals.average` | the same gap before the change. 149 rows on 114 routes, against 2,220 |
| `rivals.entry.middle.earlier.interval` | -3.3% to +0.9% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.entry.middle.earlier.routes` | 114 | `rivals.average` | routes this check could use |
| `rivals.entry.middle.earlier.together` | yes | `rivals.average` | the groups moved together before the change |
| `rivals.entry.middle.interval` | -3.4% to +3.5% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.entry.middle.routes` | 184 | `rivals.average` | routes that changed |
| `rivals.exit.early` | -3.1% | `rivals.average` | beyond the comparison routes. 216 rows on 140 routes, against 1,408 |
| `rivals.exit.early.clear` | yes | `rivals.average` | the interval leaves out zero |
| `rivals.exit.early.earlier` | +0.3% | `rivals.average` | the same gap before the change. 164 rows on 107 routes, against 812 |
| `rivals.exit.early.earlier.interval` | -2.6% to +3.6% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.exit.early.earlier.routes` | 107 | `rivals.average` | routes this check could use |
| `rivals.exit.early.earlier.together` | yes | `rivals.average` | the groups moved together before the change |
| `rivals.exit.early.interval` | -5.7% to -0.9% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.exit.early.routes` | 140 | `rivals.average` | routes that changed |
| `rivals.exit.late` | +1.4% | `rivals.average` | beyond the comparison routes. 343 rows on 215 routes, against 2,737 |
| `rivals.exit.late.clear` | no | `rivals.average` | the interval leaves out zero |
| `rivals.exit.late.earlier` | +2.5% | `rivals.average` | the same gap before the change. 251 rows on 154 routes, against 2,367 |
| `rivals.exit.late.earlier.interval` | +0.6% to +4.5% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.exit.late.earlier.routes` | 154 | `rivals.average` | routes this check could use |
| `rivals.exit.late.earlier.together` | no | `rivals.average` | the groups moved together before the change |
| `rivals.exit.late.interval` | -0.3% to +3.3% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.exit.late.routes` | 215 | `rivals.average` | routes that changed |
| `rivals.exit.middle` | -1.2% | `rivals.average` | beyond the comparison routes. 340 rows on 216 routes, against 2,656 |
| `rivals.exit.middle.clear` | no | `rivals.average` | the interval leaves out zero |
| `rivals.exit.middle.earlier` | -0.4% | `rivals.average` | the same gap before the change. 254 rows on 156 routes, against 2,220 |
| `rivals.exit.middle.earlier.interval` | -2.7% to +2.3% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.exit.middle.earlier.routes` | 156 | `rivals.average` | routes this check could use |
| `rivals.exit.middle.earlier.together` | yes | `rivals.average` | the groups moved together before the change |
| `rivals.exit.middle.interval` | -3.3% to +1.1% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.exit.middle.routes` | 216 | `rivals.average` | routes that changed |
| `rivals.lasting_exit.early` | -1.1% | `rivals.average` | beyond the comparison routes. 160 rows on 100 routes, against 1,408 |
| `rivals.lasting_exit.early.clear` | no | `rivals.average` | the interval leaves out zero |
| `rivals.lasting_exit.early.earlier` | +0.8% | `rivals.average` | the same gap before the change. 126 rows on 79 routes, against 812 |
| `rivals.lasting_exit.early.earlier.interval` | -2.4% to +4.1% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.lasting_exit.early.earlier.routes` | 79 | `rivals.average` | routes this check could use |
| `rivals.lasting_exit.early.earlier.together` | yes | `rivals.average` | the groups moved together before the change |
| `rivals.lasting_exit.early.interval` | -3.7% to +1.2% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.lasting_exit.early.routes` | 100 | `rivals.average` | routes that changed |
| `rivals.lasting_exit.late` | +2.3% | `rivals.average` | beyond the comparison routes. 243 rows on 147 routes, against 2,737 |
| `rivals.lasting_exit.late.clear` | yes | `rivals.average` | the interval leaves out zero |
| `rivals.lasting_exit.late.earlier` | +2.5% | `rivals.average` | the same gap before the change. 187 rows on 112 routes, against 2,367 |
| `rivals.lasting_exit.late.earlier.interval` | +0.4% to +5.0% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.lasting_exit.late.earlier.routes` | 112 | `rivals.average` | routes this check could use |
| `rivals.lasting_exit.late.earlier.together` | no | `rivals.average` | the groups moved together before the change |
| `rivals.lasting_exit.late.interval` | +0.5% to +4.7% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.lasting_exit.late.routes` | 147 | `rivals.average` | routes that changed |
| `rivals.lasting_exit.middle` | +0.0% | `rivals.average` | beyond the comparison routes. 243 rows on 148 routes, against 2,656 |
| `rivals.lasting_exit.middle.clear` | no | `rivals.average` | the interval leaves out zero |
| `rivals.lasting_exit.middle.earlier` | -0.9% | `rivals.average` | the same gap before the change. 189 rows on 113 routes, against 2,220 |
| `rivals.lasting_exit.middle.earlier.interval` | -3.5% to +1.3% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.lasting_exit.middle.earlier.routes` | 113 | `rivals.average` | routes this check could use |
| `rivals.lasting_exit.middle.earlier.together` | yes | `rivals.average` | the groups moved together before the change |
| `rivals.lasting_exit.middle.interval` | -2.5% to +2.8% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.lasting_exit.middle.routes` | 148 | `rivals.average` | routes that changed |
| `rivals.new_entry.early` | -0.3% | `rivals.average` | beyond the comparison routes. 60 rows on 46 routes, against 1,408 |
| `rivals.new_entry.early.clear` | no | `rivals.average` | the interval leaves out zero |
| `rivals.new_entry.early.earlier` | -2.8% | `rivals.average` | the same gap before the change. 24 rows on 21 routes, against 812 |
| `rivals.new_entry.early.earlier.interval` | -7.0% to +1.3% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.new_entry.early.earlier.routes` | 21 | `rivals.average` | routes this check could use |
| `rivals.new_entry.early.earlier.together` | yes | `rivals.average` | the groups moved together before the change |
| `rivals.new_entry.early.interval` | -2.7% to +1.9% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.new_entry.early.routes` | 46 | `rivals.average` | routes that changed |
| `rivals.new_entry.late` | -4.5% | `rivals.average` | beyond the comparison routes. 98 rows on 71 routes, against 2,737 |
| `rivals.new_entry.late.clear` | yes | `rivals.average` | the interval leaves out zero |
| `rivals.new_entry.late.earlier` | -0.6% | `rivals.average` | the same gap before the change. 45 rows on 36 routes, against 2,367 |
| `rivals.new_entry.late.earlier.interval` | -3.4% to +2.2% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.new_entry.late.earlier.routes` | 36 | `rivals.average` | routes this check could use |
| `rivals.new_entry.late.earlier.together` | yes | `rivals.average` | the groups moved together before the change |
| `rivals.new_entry.late.interval` | -7.0% to -2.0% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.new_entry.late.routes` | 71 | `rivals.average` | routes that changed |
| `rivals.new_entry.late_less_early` | -0.2 points | `rivals.gap` | late buyers' difference less that of everyone who bought 22 or more days ahead, in log points |
| `rivals.new_entry.late_less_early.clear` | no | `rivals.gap` | the interval leaves out zero |
| `rivals.new_entry.late_less_early.interval` | -3.0 to +2.4 points | `rivals.gap` | 95% |
| `rivals.new_entry.middle` | -4.9% | `rivals.average` | beyond the comparison routes. 97 rows on 71 routes, against 2,656 |
| `rivals.new_entry.middle.clear` | yes | `rivals.average` | the interval leaves out zero |
| `rivals.new_entry.middle.earlier` | +0.9% | `rivals.average` | the same gap before the change. 44 rows on 35 routes, against 2,220 |
| `rivals.new_entry.middle.earlier.interval` | -1.7% to +3.0% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.new_entry.middle.earlier.routes` | 35 | `rivals.average` | routes this check could use |
| `rivals.new_entry.middle.earlier.together` | yes | `rivals.average` | the groups moved together before the change |
| `rivals.new_entry.middle.interval` | -7.0% to -2.8% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.new_entry.middle.routes` | 71 | `rivals.average` | routes that changed |
| `rivals.raw.early.other_routes` | +17% | `rivals.spirit_rows` | other airlines' fares, July to September 2026 against a year earlier, with nothing taken out |
| `rivals.raw.early.spirit_routes` | +20% | `rivals.spirit_rows` | other airlines' fares, July to September 2026 against a year earlier, with nothing taken out |
| `rivals.raw.late.other_routes` | +20% | `rivals.spirit_rows` | other airlines' fares, July to September 2026 against a year earlier, with nothing taken out |
| `rivals.raw.late.spirit_routes` | +24% | `rivals.spirit_rows` | other airlines' fares, July to September 2026 against a year earlier, with nothing taken out |
| `rivals.raw.middle.other_routes` | +25% | `rivals.spirit_rows` | other airlines' fares, July to September 2026 against a year earlier, with nothing taken out |
| `rivals.raw.middle.spirit_routes` | +29% | `rivals.spirit_rows` | other airlines' fares, July to September 2026 against a year earlier, with nothing taken out |
| `rivals.seasonal_entry.early` | +5.9% | `rivals.average` | beyond the comparison routes. 84 rows on 63 routes, against 1,408 |
| `rivals.seasonal_entry.early.clear` | yes | `rivals.average` | the interval leaves out zero |
| `rivals.seasonal_entry.early.earlier` | +0.4% | `rivals.average` | the same gap before the change. 41 rows on 31 routes, against 812 |
| `rivals.seasonal_entry.early.earlier.interval` | -3.7% to +3.9% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.seasonal_entry.early.earlier.routes` | 31 | `rivals.average` | routes this check could use |
| `rivals.seasonal_entry.early.earlier.together` | yes | `rivals.average` | the groups moved together before the change |
| `rivals.seasonal_entry.early.interval` | +1.0% to +10.0% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.seasonal_entry.early.routes` | 63 | `rivals.average` | routes that changed |
| `rivals.seasonal_entry.late` | +1.7% | `rivals.average` | beyond the comparison routes. 160 rows on 118 routes, against 2,737 |
| `rivals.seasonal_entry.late.clear` | no | `rivals.average` | the interval leaves out zero |
| `rivals.seasonal_entry.late.earlier` | +0.6% | `rivals.average` | the same gap before the change. 109 rows on 83 routes, against 2,367 |
| `rivals.seasonal_entry.late.earlier.interval` | -1.3% to +3.2% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.seasonal_entry.late.earlier.routes` | 83 | `rivals.average` | routes this check could use |
| `rivals.seasonal_entry.late.earlier.together` | yes | `rivals.average` | the groups moved together before the change |
| `rivals.seasonal_entry.late.interval` | -1.3% to +4.8% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.seasonal_entry.late.routes` | 118 | `rivals.average` | routes that changed |
| `rivals.seasonal_entry.middle` | +3.8% | `rivals.average` | beyond the comparison routes. 158 rows on 116 routes, against 2,656 |
| `rivals.seasonal_entry.middle.clear` | no | `rivals.average` | the interval leaves out zero |
| `rivals.seasonal_entry.middle.earlier` | -1.7% | `rivals.average` | the same gap before the change. 105 rows on 80 routes, against 2,220 |
| `rivals.seasonal_entry.middle.earlier.interval` | -4.3% to +0.9% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.seasonal_entry.middle.earlier.routes` | 80 | `rivals.average` | routes this check could use |
| `rivals.seasonal_entry.middle.earlier.together` | yes | `rivals.average` | the groups moved together before the change |
| `rivals.seasonal_entry.middle.interval` | -1.0% to +7.8% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.seasonal_entry.middle.routes` | 116 | `rivals.average` | routes that changed |
| `rivals.seasonal_exit.early` | -9.5% | `rivals.average` | beyond the comparison routes. 56 rows on 41 routes, against 1,403 |
| `rivals.seasonal_exit.early.clear` | yes | `rivals.average` | the interval leaves out zero |
| `rivals.seasonal_exit.early.earlier` | -1.7% | `rivals.average` | the same gap before the change. 38 rows on 29 routes, against 810 |
| `rivals.seasonal_exit.early.earlier.interval` | -7.2% to +2.4% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.seasonal_exit.early.earlier.routes` | 29 | `rivals.average` | routes this check could use |
| `rivals.seasonal_exit.early.earlier.together` | yes | `rivals.average` | the groups moved together before the change |
| `rivals.seasonal_exit.early.interval` | -12.8% to -5.5% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.seasonal_exit.early.routes` | 41 | `rivals.average` | routes that changed |
| `rivals.seasonal_exit.late` | -1.6% | `rivals.average` | beyond the comparison routes. 100 rows on 71 routes, against 2,737 |
| `rivals.seasonal_exit.late.clear` | no | `rivals.average` | the interval leaves out zero |
| `rivals.seasonal_exit.late.earlier` | +2.3% | `rivals.average` | the same gap before the change. 64 rows on 43 routes, against 2,367 |
| `rivals.seasonal_exit.late.earlier.interval` | -0.5% to +4.7% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.seasonal_exit.late.earlier.routes` | 43 | `rivals.average` | routes this check could use |
| `rivals.seasonal_exit.late.earlier.together` | yes | `rivals.average` | the groups moved together before the change |
| `rivals.seasonal_exit.late.interval` | -3.5% to +0.8% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.seasonal_exit.late.routes` | 71 | `rivals.average` | routes that changed |
| `rivals.seasonal_exit.middle` | -5.2% | `rivals.average` | beyond the comparison routes. 97 rows on 71 routes, against 2,656 |
| `rivals.seasonal_exit.middle.clear` | yes | `rivals.average` | the interval leaves out zero |
| `rivals.seasonal_exit.middle.earlier` | +1.6% | `rivals.average` | the same gap before the change. 65 rows on 44 routes, against 2,220 |
| `rivals.seasonal_exit.middle.earlier.interval` | -4.2% to +8.8% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.seasonal_exit.middle.earlier.routes` | 44 | `rivals.average` | routes this check could use |
| `rivals.seasonal_exit.middle.earlier.together` | yes | `rivals.average` | the groups moved together before the change |
| `rivals.seasonal_exit.middle.interval` | -8.2% to -1.8% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.seasonal_exit.middle.routes` | 71 | `rivals.average` | routes that changed |
| `rivals.spirit.ahead` | +2.2% | `rivals.average` | beyond the comparison routes. 371 rows on 108 routes, against 1,897 |
| `rivals.spirit.ahead.clear` | no | `rivals.average` | the interval leaves out zero |
| `rivals.spirit.ahead.earlier` | +7.1% | `rivals.average` | the same gap before the change. 353 rows on 108 routes, against 1,655 |
| `rivals.spirit.ahead.earlier.interval` | +3.3% to +10.6% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.spirit.ahead.earlier.routes` | 108 | `rivals.average` | routes this check could use |
| `rivals.spirit.ahead.earlier.together` | no | `rivals.average` | the groups moved together before the change |
| `rivals.spirit.ahead.interval` | -1.8% to +6.1% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.spirit.ahead.routes` | 108 | `rivals.average` | routes that changed |
| `rivals.spirit.ahead.september` | +2.8% | `rivals.average` | September 2026 alone, against September 2025. 109 routes |
| `rivals.spirit.ahead.september.interval` | -1.5% to +6.6% | `rivals.average` | 95% |
| `rivals.spirit.early` | -1.0% | `rivals.average` | beyond the comparison routes. 172 rows on 105 routes, against 968 |
| `rivals.spirit.early.clear` | no | `rivals.average` | the interval leaves out zero |
| `rivals.spirit.early.earlier` | +7.0% | `rivals.average` | the same gap before the change. 154 rows on 99 routes, against 525 |
| `rivals.spirit.early.earlier.interval` | +3.6% to +10.6% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.spirit.early.earlier.routes` | 99 | `rivals.average` | routes this check could use |
| `rivals.spirit.early.earlier.together` | no | `rivals.average` | the groups moved together before the change |
| `rivals.spirit.early.interval` | -4.1% to +2.4% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.spirit.early.routes` | 105 | `rivals.average` | routes that changed |
| `rivals.spirit.early.september` | -2.1% | `rivals.average` | September 2026 alone, against September 2025. 105 routes |
| `rivals.spirit.early.september.interval` | -5.6% to +1.7% | `rivals.average` | 95% |
| `rivals.spirit.late` | +1.3% | `rivals.average` | beyond the comparison routes. 198 rows on 108 routes, against 1,968 |
| `rivals.spirit.late.clear` | no | `rivals.average` | the interval leaves out zero |
| `rivals.spirit.late.earlier` | -1.8% | `rivals.average` | the same gap before the change. 199 rows on 108 routes, against 1,787 |
| `rivals.spirit.late.earlier.interval` | -4.9% to +1.0% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.spirit.late.earlier.routes` | 108 | `rivals.average` | routes this check could use |
| `rivals.spirit.late.earlier.together` | yes | `rivals.average` | the groups moved together before the change |
| `rivals.spirit.late.interval` | -2.9% to +5.5% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.spirit.late.routes` | 108 | `rivals.average` | routes that changed |
| `rivals.spirit.late.september` | +2.4% | `rivals.average` | September 2026 alone, against September 2025. 108 routes |
| `rivals.spirit.late.september.interval` | -3.2% to +7.2% | `rivals.average` | 95% |
| `rivals.spirit.late_less_early` | -0.9 points | `rivals.gap` | late buyers' difference less that of everyone who bought 22 or more days ahead, in log points |
| `rivals.spirit.late_less_early.clear` | no | `rivals.gap` | the interval leaves out zero |
| `rivals.spirit.late_less_early.interval` | -4.2 to +2.1 points | `rivals.gap` | 95% |
| `rivals.spirit.middle` | +2.9% | `rivals.average` | beyond the comparison routes. 199 rows on 108 routes, against 1,893 |
| `rivals.spirit.middle.clear` | no | `rivals.average` | the interval leaves out zero |
| `rivals.spirit.middle.earlier` | +7.2% | `rivals.average` | the same gap before the change. 199 rows on 108 routes, against 1,653 |
| `rivals.spirit.middle.earlier.interval` | +3.6% to +10.9% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.spirit.middle.earlier.routes` | 108 | `rivals.average` | routes this check could use |
| `rivals.spirit.middle.earlier.together` | no | `rivals.average` | the groups moved together before the change |
| `rivals.spirit.middle.interval` | -1.4% to +7.4% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.spirit.middle.routes` | 108 | `rivals.average` | routes that changed |
| `rivals.spirit.middle.september` | +3.9% | `rivals.average` | September 2026 alone, against September 2025. 109 routes |
| `rivals.spirit.middle.september.interval` | -0.9% to +8.2% | `rivals.average` | 95% |
| `rivals.spirit_low_fares.early` | -3.8% | `rivals.average` | beyond the comparison routes. 172 rows on 105 routes, against 968 |
| `rivals.spirit_low_fares.early.clear` | no | `rivals.average` | the interval leaves out zero |
| `rivals.spirit_low_fares.early.earlier` | +2.1% | `rivals.average` | the same gap before the change. 154 rows on 99 routes, against 525 |
| `rivals.spirit_low_fares.early.earlier.interval` | -1.6% to +5.8% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.spirit_low_fares.early.earlier.routes` | 99 | `rivals.average` | routes this check could use |
| `rivals.spirit_low_fares.early.earlier.together` | yes | `rivals.average` | the groups moved together before the change |
| `rivals.spirit_low_fares.early.interval` | -8.9% to +1.6% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.spirit_low_fares.early.routes` | 105 | `rivals.average` | routes that changed |
| `rivals.spirit_low_fares.late` | +5.0% | `rivals.average` | beyond the comparison routes. 198 rows on 108 routes, against 1,968 |
| `rivals.spirit_low_fares.late.clear` | no | `rivals.average` | the interval leaves out zero |
| `rivals.spirit_low_fares.late.earlier` | -0.2% | `rivals.average` | the same gap before the change. 199 rows on 108 routes, against 1,787 |
| `rivals.spirit_low_fares.late.earlier.interval` | -4.6% to +3.3% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.spirit_low_fares.late.earlier.routes` | 108 | `rivals.average` | routes this check could use |
| `rivals.spirit_low_fares.late.earlier.together` | yes | `rivals.average` | the groups moved together before the change |
| `rivals.spirit_low_fares.late.interval` | -1.6% to +11.2% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.spirit_low_fares.late.routes` | 108 | `rivals.average` | routes that changed |
| `rivals.spirit_low_fares.middle` | +0.5% | `rivals.average` | beyond the comparison routes. 199 rows on 108 routes, against 1,893 |
| `rivals.spirit_low_fares.middle.clear` | no | `rivals.average` | the interval leaves out zero |
| `rivals.spirit_low_fares.middle.earlier` | +0.9% | `rivals.average` | the same gap before the change. 199 rows on 108 routes, against 1,653 |
| `rivals.spirit_low_fares.middle.earlier.interval` | -3.0% to +4.7% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.spirit_low_fares.middle.earlier.routes` | 108 | `rivals.average` | routes this check could use |
| `rivals.spirit_low_fares.middle.earlier.together` | yes | `rivals.average` | the groups moved together before the change |
| `rivals.spirit_low_fares.middle.interval` | -4.8% to +6.5% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.spirit_low_fares.middle.routes` | 108 | `rivals.average` | routes that changed |
| `rivals.spirit_route.early` | +2.0% | `rivals.average` | beyond the comparison routes. 107 rows on 107 routes, against 1,004 |
| `rivals.spirit_route.early.clear` | no | `rivals.average` | the interval leaves out zero |
| `rivals.spirit_route.early.earlier` | +9.1% | `rivals.average` | the same gap before the change. 105 rows on 105 routes, against 566 |
| `rivals.spirit_route.early.earlier.interval` | +5.8% to +12.7% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.spirit_route.early.earlier.routes` | 105 | `rivals.average` | routes this check could use |
| `rivals.spirit_route.early.earlier.together` | no | `rivals.average` | the groups moved together before the change |
| `rivals.spirit_route.early.interval` | -1.1% to +5.5% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.spirit_route.early.routes` | 107 | `rivals.average` | routes that changed |
| `rivals.spirit_route.late` | +11.0% | `rivals.average` | beyond the comparison routes. 118 rows on 118 routes, against 1,974 |
| `rivals.spirit_route.late.clear` | yes | `rivals.average` | the interval leaves out zero |
| `rivals.spirit_route.late.earlier` | -9.7% | `rivals.average` | the same gap before the change. 123 rows on 123 routes, against 1,792 |
| `rivals.spirit_route.late.earlier.interval` | -12.2% to -7.0% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.spirit_route.late.earlier.routes` | 123 | `rivals.average` | routes this check could use |
| `rivals.spirit_route.late.earlier.together` | no | `rivals.average` | the groups moved together before the change |
| `rivals.spirit_route.late.interval` | +6.4% to +16.0% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.spirit_route.late.routes` | 118 | `rivals.average` | routes that changed |
| `rivals.spirit_route.middle` | +10.0% | `rivals.average` | beyond the comparison routes. 118 rows on 118 routes, against 1,894 |
| `rivals.spirit_route.middle.clear` | yes | `rivals.average` | the interval leaves out zero |
| `rivals.spirit_route.middle.earlier` | +1.9% | `rivals.average` | the same gap before the change. 122 rows on 122 routes, against 1,656 |
| `rivals.spirit_route.middle.earlier.interval` | -0.9% to +4.8% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.spirit_route.middle.earlier.routes` | 122 | `rivals.average` | routes this check could use |
| `rivals.spirit_route.middle.earlier.together` | yes | `rivals.average` | the groups moved together before the change |
| `rivals.spirit_route.middle.interval` | +5.2% to +14.2% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.spirit_route.middle.routes` | 118 | `rivals.average` | routes that changed |
| `rivals.spirit_travelers.early` | +2.8% | `rivals.average` | beyond the comparison routes. 107 rows on 107 routes, against 1,004 |
| `rivals.spirit_travelers.early.clear` | no | `rivals.average` | the interval leaves out zero |
| `rivals.spirit_travelers.early.earlier` | +84.0% | `rivals.average` | the same gap before the change. 105 rows on 105 routes, against 566 |
| `rivals.spirit_travelers.early.earlier.interval` | +62.8% to +106.1% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.spirit_travelers.early.earlier.routes` | 105 | `rivals.average` | routes this check could use |
| `rivals.spirit_travelers.early.earlier.together` | no | `rivals.average` | the groups moved together before the change |
| `rivals.spirit_travelers.early.interval` | -4.8% to +10.2% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.spirit_travelers.early.routes` | 107 | `rivals.average` | routes that changed |
| `rivals.spirit_travelers.late` | -12.6% | `rivals.average` | beyond the comparison routes. 118 rows on 118 routes, against 1,974 |
| `rivals.spirit_travelers.late.clear` | yes | `rivals.average` | the interval leaves out zero |
| `rivals.spirit_travelers.late.earlier` | +19.8% | `rivals.average` | the same gap before the change. 123 rows on 123 routes, against 1,792 |
| `rivals.spirit_travelers.late.earlier.interval` | +14.3% to +26.0% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.spirit_travelers.late.earlier.routes` | 123 | `rivals.average` | routes this check could use |
| `rivals.spirit_travelers.late.earlier.together` | no | `rivals.average` | the groups moved together before the change |
| `rivals.spirit_travelers.late.interval` | -16.9% to -7.9% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.spirit_travelers.late.routes` | 118 | `rivals.average` | routes that changed |
| `rivals.spirit_travelers.middle` | -5.2% | `rivals.average` | beyond the comparison routes. 118 rows on 118 routes, against 1,894 |
| `rivals.spirit_travelers.middle.clear` | yes | `rivals.average` | the interval leaves out zero |
| `rivals.spirit_travelers.middle.earlier` | +50.7% | `rivals.average` | the same gap before the change. 122 rows on 122 routes, against 1,656 |
| `rivals.spirit_travelers.middle.earlier.interval` | +40.5% to +60.6% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.spirit_travelers.middle.earlier.routes` | 122 | `rivals.average` | routes this check could use |
| `rivals.spirit_travelers.middle.earlier.together` | no | `rivals.average` | the groups moved together before the change |
| `rivals.spirit_travelers.middle.interval` | -9.2% to -0.5% | `rivals.average` | 95%, from 500 redraws of whole routes |
| `rivals.spirit_travelers.middle.routes` | 118 | `rivals.average` | routes that changed |

## scores

| Key | Shown as | Made by | Note |
|---|---|---|---|
| `scores.graded` | 0 | `sitedata.register` | main forecasts graded so far |
| `scores.note` | No saved forecast has been graded yet. The first grade comes when October 2026's tickets are out. | `sitedata.register` |  |

## sim

| Key | Shown as | Made by | Note |
|---|---|---|---|
| `sim.early.fare` | $230 | `report.flight_settings` | average fare paid in the window |
| `sim.early.mix` | 9% | `report.flight_settings` | share of passengers in the window |
| `sim.full` | 79% | `report.flight_settings` | of seats filled on the average domestic flight |
| `sim.high.fixed.fares` | $230 | `simulate.solve` | early, middle and late |
| `sim.high.fixed.full` | 83% | `simulate.solve` | simulated: average share of seats sold |
| `sim.high.fixed.range` | $17,250 to $29,440 | `simulate.play` | simulated: the middle 80% of 20,000 flights |
| `sim.high.fixed.revenue` | $24,510 | `simulate.solve` | simulated: average revenue from one flight |
| `sim.high.fixed.sold_out` | 26% | `simulate.play` | simulated: flights that sold every seat |
| `sim.high.fixed_over_today` | -1.1% | `simulate.solve` | simulated: average revenue |
| `sim.high.ladder.fares` | $210, $210, $270 | `simulate.solve` | early, middle and late |
| `sim.high.ladder.full` | 81% | `simulate.solve` | simulated: average share of seats sold |
| `sim.high.ladder.range` | $17,460 to $30,300 | `simulate.play` | simulated: the middle 80% of 20,000 flights |
| `sim.high.ladder.revenue` | $24,849 | `simulate.solve` | simulated: average revenue from one flight |
| `sim.high.ladder.sold_out` | 22% | `simulate.play` | simulated: flights that sold every seat |
| `sim.high.ladder_over_fixed` | +1.4% | `simulate.solve` | simulated: average revenue |
| `sim.high.ladder_over_today` | +0.3% | `simulate.solve` | simulated: average revenue |
| `sim.high.seats.full` | 94% | `simulate.solve` | simulated: average share of seats sold |
| `sim.high.seats.range` | $19,100 to $31,580 | `simulate.play` | simulated: the middle 80% of 20,000 flights |
| `sim.high.seats.revenue` | $26,056 | `simulate.solve` | simulated: average revenue from one flight |
| `sim.high.seats.sold_out` | 32% | `simulate.play` | simulated: flights that sold every seat |
| `sim.high.seats_over_fixed` | +6.3% | `simulate.solve` | simulated: average revenue |
| `sim.high.seats_over_ladder` | +4.9% | `simulate.solve` | simulated: average revenue |
| `sim.high.seats_over_today` | +5.1% | `simulate.solve` | simulated: average revenue |
| `sim.high.today.fares` | $230, $208, $284 | `simulate.solve` | early, middle and late |
| `sim.high.today.full` | 79% | `simulate.solve` | simulated: average share of seats sold |
| `sim.high.today.range` | $17,219 to $31,089 | `simulate.play` | simulated: the middle 80% of 20,000 flights |
| `sim.high.today.revenue` | $24,786 | `simulate.solve` | simulated: average revenue from one flight |
| `sim.high.today.sold_out` | 18% | `simulate.play` | simulated: flights that sold every seat |
| `sim.late.fare` | $284 | `report.flight_settings` | average fare paid in the window |
| `sim.late.mix` | 47% | `report.flight_settings` | share of passengers in the window |
| `sim.low.fixed.fares` | $360 | `simulate.solve` | early, middle and late |
| `sim.low.fixed.full` | 57% | `simulate.solve` | simulated: average share of seats sold |
| `sim.low.fixed.range` | $17,640 to $34,920 | `simulate.play` | simulated: the middle 80% of 20,000 flights |
| `sim.low.fixed.revenue` | $26,262 | `simulate.solve` | simulated: average revenue from one flight |
| `sim.low.fixed.sold_out` | 0% | `simulate.play` | simulated: flights that sold every seat |
| `sim.low.fixed_over_today` | +6.0% | `simulate.solve` | simulated: average revenue |
| `sim.low.ladder.fares` | $270, $270, $480 | `simulate.solve` | early, middle and late |
| `sim.low.ladder.full` | 59% | `simulate.solve` | simulated: average share of seats sold |
| `sim.low.ladder.range` | $18,330 to $36,570 | `simulate.play` | simulated: the middle 80% of 20,000 flights |
| `sim.low.ladder.revenue` | $27,356 | `simulate.solve` | simulated: average revenue from one flight |
| `sim.low.ladder.sold_out` | 0% | `simulate.play` | simulated: flights that sold every seat |
| `sim.low.ladder_over_fixed` | +4.2% | `simulate.solve` | simulated: average revenue |
| `sim.low.ladder_over_today` | +10.4% | `simulate.solve` | simulated: average revenue |
| `sim.low.seats.full` | 60% | `simulate.solve` | simulated: average share of seats sold |
| `sim.low.seats.range` | $18,350 to $36,641 | `simulate.play` | simulated: the middle 80% of 20,000 flights |
| `sim.low.seats.revenue` | $27,365 | `simulate.solve` | simulated: average revenue from one flight |
| `sim.low.seats.sold_out` | 0% | `simulate.play` | simulated: flights that sold every seat |
| `sim.low.seats_over_fixed` | +4.2% | `simulate.solve` | simulated: average revenue |
| `sim.low.seats_over_ladder` | +0.0% | `simulate.solve` | simulated: average revenue |
| `sim.low.seats_over_today` | +10.4% | `simulate.solve` | simulated: average revenue |
| `sim.low.today.fares` | $230, $208, $284 | `simulate.solve` | early, middle and late |
| `sim.low.today.full` | 79% | `simulate.solve` | simulated: average share of seats sold |
| `sim.low.today.range` | $17,140 to $31,102 | `simulate.play` | simulated: the middle 80% of 20,000 flights |
| `sim.low.today.revenue` | $24,786 | `simulate.solve` | simulated: average revenue from one flight |
| `sim.low.today.sold_out` | 18% | `simulate.play` | simulated: flights that sold every seat |
| `sim.middle.fare` | $208 | `report.flight_settings` | average fare paid in the window |
| `sim.middle.fixed.fares` | $250 | `simulate.solve` | early, middle and late |
| `sim.middle.fixed.full` | 75% | `simulate.solve` | simulated: average share of seats sold |
| `sim.middle.fixed.range` | $16,500 to $32,000 | `simulate.play` | simulated: the middle 80% of 20,000 flights |
| `sim.middle.fixed.revenue` | $24,095 | `simulate.solve` | simulated: average revenue from one flight |
| `sim.middle.fixed.sold_out` | 12% | `simulate.play` | simulated: flights that sold every seat |
| `sim.middle.fixed_over_today` | -2.8% | `simulate.solve` | simulated: average revenue |
| `sim.middle.ladder.fares` | $210, $210, $350 | `simulate.solve` | early, middle and late |
| `sim.middle.ladder.full` | 73% | `simulate.solve` | simulated: average share of seats sold |
| `sim.middle.ladder.range` | $17,150 to $33,180 | `simulate.play` | simulated: the middle 80% of 20,000 flights |
| `sim.middle.ladder.revenue` | $25,190 | `simulate.solve` | simulated: average revenue from one flight |
| `sim.middle.ladder.sold_out` | 8% | `simulate.play` | simulated: flights that sold every seat |
| `sim.middle.ladder_over_fixed` | +4.5% | `simulate.solve` | simulated: average revenue |
| `sim.middle.ladder_over_today` | +1.6% | `simulate.solve` | simulated: average revenue |
| `sim.middle.mix` | 43% | `report.flight_settings` | share of passengers in the window |
| `sim.middle.seats.full` | 85% | `simulate.solve` | simulated: average share of seats sold |
| `sim.middle.seats.range` | $17,480 to $32,710 | `simulate.play` | simulated: the middle 80% of 20,000 flights |
| `sim.middle.seats.revenue` | $25,471 | `simulate.solve` | simulated: average revenue from one flight |
| `sim.middle.seats.sold_out` | 15% | `simulate.play` | simulated: flights that sold every seat |
| `sim.middle.seats_over_fixed` | +5.7% | `simulate.solve` | simulated: average revenue |
| `sim.middle.seats_over_ladder` | +1.1% | `simulate.solve` | simulated: average revenue |
| `sim.middle.seats_over_today` | +2.8% | `simulate.solve` | simulated: average revenue |
| `sim.middle.today.fares` | $230, $208, $284 | `simulate.solve` | early, middle and late |
| `sim.middle.today.full` | 79% | `simulate.solve` | simulated: average share of seats sold |
| `sim.middle.today.range` | $17,173 to $31,102 | `simulate.play` | simulated: the middle 80% of 20,000 flights |
| `sim.middle.today.revenue` | $24,786 | `simulate.solve` | simulated: average revenue from one flight |
| `sim.middle.today.sold_out` | 18% | `simulate.play` | simulated: flights that sold every seat |
| `sim.seats` | 128 | `report.flight_settings` | average seats on a domestic flight, 202510 to 202609 |

## sql

| Key | Shown as | Made by | Note |
|---|---|---|---|
| `sql.compared` | 143 | `cli.sql` | numbers from the queries in sql/ compared with this registry, all the same |

## three

| Key | Shown as | Made by | Note |
|---|---|---|---|
| `three.AA.SFO.gap` | +49% | `cases.register` | American's gap from JFK to SFO, July to September 2026 |
| `three.AA.SFO.seats` | 105 | `cases.register` | seats on its average flight there |
| `three.AA.SNA.gap` | +67% | `cases.register` | American's gap from JFK to SNA, July to September 2026 |
| `three.AA.SNA.seats` | 102 | `cases.register` | seats on its average flight there |
| `three.AA.ahead.fare` | $437 | `cases.register` | average each way, July to September 2026 |
| `three.AA.ahead.fare_ago` | $458 | `cases.register` | average each way, July to September 2025 |
| `three.AA.ahead.gap` | +37% | `cases.register` | July to September 2026 |
| `three.AA.ahead.gap_ago` | +74% | `cases.register` | July to September 2025 |
| `three.AA.ahead.normal` | $318 | `cases.register` | average normal fare, July to September 2026 |
| `three.AA.ahead.normal_ago` | $263 | `cases.register` | average normal fare, July to September 2025 |
| `three.AA.all.fare` | $562 | `cases.register` | average each way, July to September 2026 |
| `three.AA.all.fare_ago` | $559 | `cases.register` | average each way, July to September 2025 |
| `three.AA.all.gap` | +45% | `cases.register` | July to September 2026 |
| `three.AA.all.gap_ago` | +75% | `cases.register` | July to September 2025 |
| `three.AA.all.normal` | $387 | `cases.register` | average normal fare, July to September 2026 |
| `three.AA.all.normal_ago` | $319 | `cases.register` | average normal fare, July to September 2025 |
| `three.AA.costly_money` | 43% | `cases.costly` | share of what people paid that came from them |
| `three.AA.costly_tickets` | 16% | `cases.costly` | share of its tickets that cost $1,000 or more each way |
| `three.AA.counted` | 65% | `cases.register` | of the people on its planes, the share on the tickets counted here, with a round trip counted both ways. Estimated from the sample |
| `three.AA.early.fare` | $363 | `cases.register` | average each way, July to September 2026 |
| `three.AA.early.fare_ago` | $381 | `cases.register` | average each way, July to September 2025 |
| `three.AA.early.gap` | +17% | `cases.register` | July to September 2026 |
| `three.AA.early.gap_ago` | +47% | `cases.register` | July to September 2025 |
| `three.AA.early.normal` | $309 | `cases.register` | average normal fare, July to September 2026 |
| `three.AA.early.normal_ago` | $260 | `cases.register` | average normal fare, July to September 2025 |
| `three.AA.fare_change` | +1% | `cases.register` | July to September 2026 over the same months of 2025 |
| `three.AA.flights_change` | +9% | `cases.register` | July to September 2026 over the same months of 2025 |
| `three.AA.full` | 89% | `cases.register` | share of its seats filled, July to September 2026 |
| `three.AA.late.fare` | $662 | `cases.register` | average each way, July to September 2026 |
| `three.AA.late.fare_ago` | $638 | `cases.register` | average each way, July to September 2025 |
| `three.AA.late.gap` | +50% | `cases.register` | July to September 2026 |
| `three.AA.late.gap_ago` | +75% | `cases.register` | July to September 2025 |
| `three.AA.late.normal` | $442 | `cases.register` | average normal fare, July to September 2026 |
| `three.AA.late.normal_ago` | $364 | `cases.register` | average normal fare, July to September 2025 |
| `three.AA.marked` | 4% | `cases.costly` | share of its tickets here left out because the DollarCred field marks them |
| `three.AA.marked_fare` | $3,079 | `cases.costly` | their average each way |
| `three.AA.middle.fare` | $461 | `cases.register` | average each way, July to September 2026 |
| `three.AA.middle.fare_ago` | $484 | `cases.register` | average each way, July to September 2025 |
| `three.AA.middle.gap` | +44% | `cases.register` | July to September 2026 |
| `three.AA.middle.gap_ago` | +83% | `cases.register` | July to September 2025 |
| `three.AA.middle.normal` | $321 | `cases.register` | average normal fare, July to September 2026 |
| `three.AA.middle.normal_ago` | $265 | `cases.register` | average normal fare, July to September 2025 |
| `three.AA.month.202507.all` | +67% | `cases.register` | gap from normal in the month |
| `three.AA.month.202507.early` | +35% | `cases.register` | gap from normal in the month |
| `three.AA.month.202507.late` | +72% | `cases.register` | gap from normal in the month |
| `three.AA.month.202507.middle` | +72% | `cases.register` | gap from normal in the month |
| `three.AA.month.202508.all` | +74% | `cases.register` | gap from normal in the month |
| `three.AA.month.202508.early` | +45% | `cases.register` | gap from normal in the month |
| `three.AA.month.202508.late` | +79% | `cases.register` | gap from normal in the month |
| `three.AA.month.202508.middle` | +71% | `cases.register` | gap from normal in the month |
| `three.AA.month.202509.all` | +84% | `cases.register` | gap from normal in the month |
| `three.AA.month.202509.early` | +76% | `cases.register` | gap from normal in the month |
| `three.AA.month.202509.late` | +75% | `cases.register` | gap from normal in the month |
| `three.AA.month.202509.middle` | +108% | `cases.register` | gap from normal in the month |
| `three.AA.month.202510.all` | +65% | `cases.register` | gap from normal in the month |
| `three.AA.month.202510.early` | +64% | `cases.register` | gap from normal in the month |
| `three.AA.month.202510.late` | +68% | `cases.register` | gap from normal in the month |
| `three.AA.month.202510.middle` | +61% | `cases.register` | gap from normal in the month |
| `three.AA.month.202511.all` | +59% | `cases.register` | gap from normal in the month |
| `three.AA.month.202511.early` | +29% | `cases.register` | gap from normal in the month |
| `three.AA.month.202511.late` | +69% | `cases.register` | gap from normal in the month |
| `three.AA.month.202511.middle` | +50% | `cases.register` | gap from normal in the month |
| `three.AA.month.202512.all` | +56% | `cases.register` | gap from normal in the month |
| `three.AA.month.202512.early` | +31% | `cases.register` | gap from normal in the month |
| `three.AA.month.202512.late` | +67% | `cases.register` | gap from normal in the month |
| `three.AA.month.202512.middle` | +49% | `cases.register` | gap from normal in the month |
| `three.AA.month.202601.all` | +48% | `cases.register` | gap from normal in the month |
| `three.AA.month.202601.early` | +19% | `cases.register` | gap from normal in the month |
| `three.AA.month.202601.late` | +60% | `cases.register` | gap from normal in the month |
| `three.AA.month.202601.middle` | +30% | `cases.register` | gap from normal in the month |
| `three.AA.month.202602.all` | +31% | `cases.register` | gap from normal in the month |
| `three.AA.month.202602.early` | +7% | `cases.register` | gap from normal in the month |
| `three.AA.month.202602.late` | +38% | `cases.register` | gap from normal in the month |
| `three.AA.month.202602.middle` | +19% | `cases.register` | gap from normal in the month |
| `three.AA.month.202603.all` | +28% | `cases.register` | gap from normal in the month |
| `three.AA.month.202603.early` | +2% | `cases.register` | gap from normal in the month |
| `three.AA.month.202603.late` | +37% | `cases.register` | gap from normal in the month |
| `three.AA.month.202603.middle` | +16% | `cases.register` | gap from normal in the month |
| `three.AA.month.202604.all` | +35% | `cases.register` | gap from normal in the month |
| `three.AA.month.202604.early` | +14% | `cases.register` | gap from normal in the month |
| `three.AA.month.202604.late` | +42% | `cases.register` | gap from normal in the month |
| `three.AA.month.202604.middle` | +27% | `cases.register` | gap from normal in the month |
| `three.AA.month.202605.all` | +33% | `cases.register` | gap from normal in the month |
| `three.AA.month.202605.early` | +26% | `cases.register` | gap from normal in the month |
| `three.AA.month.202605.late` | +28% | `cases.register` | gap from normal in the month |
| `three.AA.month.202605.middle` | +44% | `cases.register` | gap from normal in the month |
| `three.AA.month.202606.all` | +33% | `cases.register` | gap from normal in the month |
| `three.AA.month.202606.early` | +32% | `cases.register` | gap from normal in the month |
| `three.AA.month.202606.late` | +42% | `cases.register` | gap from normal in the month |
| `three.AA.month.202606.middle` | +22% | `cases.register` | gap from normal in the month |
| `three.AA.month.202607.all` | +44% | `cases.register` | gap from normal in the month |
| `three.AA.month.202607.early` | +16% | `cases.register` | gap from normal in the month |
| `three.AA.month.202607.late` | +53% | `cases.register` | gap from normal in the month |
| `three.AA.month.202607.middle` | +34% | `cases.register` | gap from normal in the month |
| `three.AA.month.202608.all` | +45% | `cases.register` | gap from normal in the month |
| `three.AA.month.202608.early` | +8% | `cases.register` | gap from normal in the month |
| `three.AA.month.202608.late` | +50% | `cases.register` | gap from normal in the month |
| `three.AA.month.202608.middle` | +45% | `cases.register` | gap from normal in the month |
| `three.AA.month.202609.all` | +47% | `cases.register` | gap from normal in the month |
| `three.AA.month.202609.early` | +33% | `cases.register` | gap from normal in the month |
| `three.AA.month.202609.late` | +46% | `cases.register` | gap from normal in the month |
| `three.AA.month.202609.middle` | +52% | `cases.register` | gap from normal in the month |
| `three.AA.normal_change` | +21% | `cases.register` | July to September 2026 over the same months of 2025 |
| `three.AA.passengers_change` | +43% | `cases.register` | July to September 2026 over the same months of 2025 |
| `three.AA.people_change` | +26% | `cases.register` | July to September 2026 over the same months of 2025 |
| `three.AA.place` | 2nd | `normal.review` | its place on the review by dollars from normal |
| `three.AA.rest` | $376 | `cases.costly` | its average without the tickets of $1,000 or more |
| `three.AA.rest_and_normal` | -3% | `cases.costly` | that average next to its normal fare, which includes some expensive tickets from other routes |
| `three.AA.seats` | 118 | `cases.register` | seats on its average flight, July to September 2026 |
| `three.AA.seats_ago` | 102 | `cases.register` | the same in 2025 |
| `three.AA.seats_and_gap` | -0.77 | `cases.register` | correlation over the 15 months between seats on its average flight and its gap from normal |
| `three.AA.with.AA.fare` | $562 | `cases.register` | average each way, July to September 2026 |
| `three.AA.with.AA.fare_ago` | $559 | `cases.register` | average each way, July to September 2025 |
| `three.AA.with.AA.flights` | 1,776 | `cases.register` | both directions, July to September 2026 |
| `three.AA.with.AA.flights_ago` | 1,623 | `cases.register` | both directions, July to September 2025 |
| `three.AA.with.AA.gap` | +45% | `cases.register` | July to September 2026 |
| `three.AA.with.AA.gap_ago` | +75% | `cases.register` | July to September 2025 |
| `three.AA.with.AA.normal` | $387 | `cases.register` | average normal fare, July to September 2026 |
| `three.AA.with.AA.normal_ago` | $319 | `cases.register` | average normal fare, July to September 2025 |
| `three.AA.with.AA.passengers` | 86,000 | `cases.register` | estimated, July to September 2026. A round trip counts once |
| `three.AA.with.AA.passengers_ago` | 60,000 | `cases.register` | estimated, July to September 2025. A round trip counts once |
| `three.AA.with.B6.fare` | $388 | `cases.register` | average each way, July to September 2026 |
| `three.AA.with.B6.fare_ago` | $340 | `cases.register` | average each way, July to September 2025 |
| `three.AA.with.B6.fare_change` | +14% | `cases.register` | July to September 2026 over the same months of 2025 |
| `three.AA.with.B6.flights` | 1,710 | `cases.register` | both directions, July to September 2026 |
| `three.AA.with.B6.flights_ago` | 1,808 | `cases.register` | both directions, July to September 2025 |
| `three.AA.with.B6.gap` | +12% | `cases.register` | July to September 2026 |
| `three.AA.with.B6.gap_ago` | +15% | `cases.register` | July to September 2025 |
| `three.AA.with.B6.normal` | $345 | `cases.register` | average normal fare, July to September 2026 |
| `three.AA.with.B6.normal_ago` | $295 | `cases.register` | average normal fare, July to September 2025 |
| `three.AA.with.B6.passengers` | 134,600 | `cases.register` | estimated, July to September 2026. A round trip counts once |
| `three.AA.with.B6.passengers_ago` | 112,600 | `cases.register` | estimated, July to September 2025. A round trip counts once |
| `three.AA.with.B6.passengers_change` | +19% | `cases.register` | July to September 2026 over the same months of 2025 |
| `three.AA.with.DL.fare` | $549 | `cases.register` | average each way, July to September 2026 |
| `three.AA.with.DL.fare_ago` | $496 | `cases.register` | average each way, July to September 2025 |
| `three.AA.with.DL.fare_change` | +11% | `cases.register` | July to September 2026 over the same months of 2025 |
| `three.AA.with.DL.flights` | 1,659 | `cases.register` | both directions, July to September 2026 |
| `three.AA.with.DL.flights_ago` | 1,690 | `cases.register` | both directions, July to September 2025 |
| `three.AA.with.DL.gap` | +26% | `cases.register` | July to September 2026 |
| `three.AA.with.DL.gap_ago` | +36% | `cases.register` | July to September 2025 |
| `three.AA.with.DL.normal` | $434 | `cases.register` | average normal fare, July to September 2026 |
| `three.AA.with.DL.normal_ago` | $364 | `cases.register` | average normal fare, July to September 2025 |
| `three.AA.with.DL.passengers` | 147,300 | `cases.register` | estimated, July to September 2026. A round trip counts once |
| `three.AA.with.DL.passengers_ago` | 155,100 | `cases.register` | estimated, July to September 2025. A round trip counts once |
| `three.AA.with.DL.passengers_change` | -5% | `cases.register` | July to September 2026 over the same months of 2025 |
| `three.AA.with.F9.fare_ago` | $197 | `cases.register` | average each way, July to September 2025 |
| `three.AA.with.F9.flights_ago` | 184 | `cases.register` | both directions, July to September 2025 |
| `three.AA.with.F9.gap_ago` | +22% | `cases.register` | July to September 2025 |
| `three.AA.with.F9.normal_ago` | $162 | `cases.register` | average normal fare, July to September 2025 |
| `three.AA.with.F9.passengers_ago` | 28,700 | `cases.register` | estimated, July to September 2025. A round trip counts once |
| `three.DL.ahead.fare` | $137 | `cases.register` | average each way, July to September 2026 |
| `three.DL.ahead.fare_ago` | $158 | `cases.register` | average each way, July to September 2025 |
| `three.DL.ahead.gap` | -49% | `cases.register` | July to September 2026 |
| `three.DL.ahead.gap_ago` | -27% | `cases.register` | July to September 2025 |
| `three.DL.ahead.normal` | $267 | `cases.register` | average normal fare, July to September 2026 |
| `three.DL.ahead.normal_ago` | $218 | `cases.register` | average normal fare, July to September 2025 |
| `three.DL.all.fare` | $235 | `cases.register` | average each way, July to September 2026 |
| `three.DL.all.fare_ago` | $249 | `cases.register` | average each way, July to September 2025 |
| `three.DL.all.gap` | -31% | `cases.register` | July to September 2026 |
| `three.DL.all.gap_ago` | -14% | `cases.register` | July to September 2025 |
| `three.DL.all.normal` | $339 | `cases.register` | average normal fare, July to September 2026 |
| `three.DL.all.normal_ago` | $289 | `cases.register` | average normal fare, July to September 2025 |
| `three.DL.connecting` | $178 | `cases.connecting` | average for this flight on Delta's connecting tickets bought 22 days or more ahead, July to September 2026, splitting each ticket by miles |
| `three.DL.counted` | 39% | `cases.register` | of the people on its planes, the share on the tickets counted here, with a round trip counted both ways. Estimated from the sample |
| `three.DL.early.fare` | $131 | `cases.register` | average each way, July to September 2026 |
| `three.DL.early.fare_ago` | $159 | `cases.register` | average each way, July to September 2025 |
| `three.DL.early.gap` | -49% | `cases.register` | July to September 2026 |
| `three.DL.early.gap_ago` | -25% | `cases.register` | July to September 2025 |
| `three.DL.early.normal` | $254 | `cases.register` | average normal fare, July to September 2026 |
| `three.DL.early.normal_ago` | $212 | `cases.register` | average normal fare, July to September 2025 |
| `three.DL.fare_change` | -5% | `cases.register` | July to September 2026 over the same months of 2025 |
| `three.DL.flights_change` | +12% | `cases.register` | July to September 2026 over the same months of 2025 |
| `three.DL.flown.F9.202602` | 54 | `cases.register` | flights that month, both directions, February 2026 |
| `three.DL.flown.F9.202603` | 109 | `cases.register` | flights that month, both directions, March 2026 |
| `three.DL.flown.NK.202504` | 174 | `cases.register` | flights that month, both directions, April 2025 |
| `three.DL.flown.NK.202604` | 87 | `cases.register` | flights that month, both directions, April 2026 |
| `three.DL.full` | 87% | `cases.register` | share of its seats filled, July to September 2026 |
| `three.DL.june.flights_change` | +2% | `cases.register` | June 2026 over June 2025 |
| `three.DL.june.full` | 91% | `cases.register` | share of its seats filled in June 2026 |
| `three.DL.late.fare` | $377 | `cases.register` | average each way, July to September 2026 |
| `three.DL.late.fare_ago` | $343 | `cases.register` | average each way, July to September 2025 |
| `three.DL.late.gap` | -15% | `cases.register` | July to September 2026 |
| `three.DL.late.gap_ago` | -6% | `cases.register` | July to September 2025 |
| `three.DL.late.normal` | $444 | `cases.register` | average normal fare, July to September 2026 |
| `three.DL.late.normal_ago` | $363 | `cases.register` | average normal fare, July to September 2025 |
| `three.DL.middle.fare` | $138 | `cases.register` | average each way, July to September 2026 |
| `three.DL.middle.fare_ago` | $158 | `cases.register` | average each way, July to September 2025 |
| `three.DL.middle.gap` | -49% | `cases.register` | July to September 2026 |
| `three.DL.middle.gap_ago` | -28% | `cases.register` | July to September 2025 |
| `three.DL.middle.normal` | $269 | `cases.register` | average normal fare, July to September 2026 |
| `three.DL.middle.normal_ago` | $219 | `cases.register` | average normal fare, July to September 2025 |
| `three.DL.month.202507.all` | -20% | `cases.register` | gap from normal in the month |
| `three.DL.month.202507.early` | -29% | `cases.register` | gap from normal in the month |
| `three.DL.month.202507.late` | -14% | `cases.register` | gap from normal in the month |
| `three.DL.month.202507.middle` | -28% | `cases.register` | gap from normal in the month |
| `three.DL.month.202508.all` | -12% | `cases.register` | gap from normal in the month |
| `three.DL.month.202508.early` | -25% | `cases.register` | gap from normal in the month |
| `three.DL.month.202508.late` | -3% | `cases.register` | gap from normal in the month |
| `three.DL.month.202508.middle` | -27% | `cases.register` | gap from normal in the month |
| `three.DL.month.202509.all` | -8% | `cases.register` | gap from normal in the month |
| `three.DL.month.202509.early` | -17% | `cases.register` | gap from normal in the month |
| `three.DL.month.202509.late` | +2% | `cases.register` | gap from normal in the month |
| `three.DL.month.202509.middle` | -28% | `cases.register` | gap from normal in the month |
| `three.DL.month.202510.all` | -10% | `cases.register` | gap from normal in the month |
| `three.DL.month.202510.early` | -23% | `cases.register` | gap from normal in the month |
| `three.DL.month.202510.late` | +1% | `cases.register` | gap from normal in the month |
| `three.DL.month.202510.middle` | -26% | `cases.register` | gap from normal in the month |
| `three.DL.month.202511.all` | -7% | `cases.register` | gap from normal in the month |
| `three.DL.month.202511.early` | -22% | `cases.register` | gap from normal in the month |
| `three.DL.month.202511.late` | +1% | `cases.register` | gap from normal in the month |
| `three.DL.month.202511.middle` | -19% | `cases.register` | gap from normal in the month |
| `three.DL.month.202512.all` | -12% | `cases.register` | gap from normal in the month |
| `three.DL.month.202512.early` | -21% | `cases.register` | gap from normal in the month |
| `three.DL.month.202512.late` | -6% | `cases.register` | gap from normal in the month |
| `three.DL.month.202512.middle` | -21% | `cases.register` | gap from normal in the month |
| `three.DL.month.202601.all` | -7% | `cases.register` | gap from normal in the month |
| `three.DL.month.202601.early` | -5% | `cases.register` | gap from normal in the month |
| `three.DL.month.202601.late` | -2% | `cases.register` | gap from normal in the month |
| `three.DL.month.202601.middle` | -23% | `cases.register` | gap from normal in the month |
| `three.DL.month.202602.all` | -12% | `cases.register` | gap from normal in the month |
| `three.DL.month.202602.early` | -25% | `cases.register` | gap from normal in the month |
| `three.DL.month.202602.late` | -3% | `cases.register` | gap from normal in the month |
| `three.DL.month.202602.middle` | -29% | `cases.register` | gap from normal in the month |
| `three.DL.month.202603.all` | -11% | `cases.register` | gap from normal in the month |
| `three.DL.month.202603.early` | +6% | `cases.register` | gap from normal in the month |
| `three.DL.month.202603.late` | -6% | `cases.register` | gap from normal in the month |
| `three.DL.month.202603.middle` | -24% | `cases.register` | gap from normal in the month |
| `three.DL.month.202604.all` | -22% | `cases.register` | gap from normal in the month |
| `three.DL.month.202604.early` | -3% | `cases.register` | gap from normal in the month |
| `three.DL.month.202604.late` | -14% | `cases.register` | gap from normal in the month |
| `three.DL.month.202604.middle` | -33% | `cases.register` | gap from normal in the month |
| `three.DL.month.202605.all` | -37% | `cases.register` | gap from normal in the month |
| `three.DL.month.202605.early` | -17% | `cases.register` | gap from normal in the month |
| `three.DL.month.202605.late` | -30% | `cases.register` | gap from normal in the month |
| `three.DL.month.202605.middle` | -50% | `cases.register` | gap from normal in the month |
| `three.DL.month.202606.all` | -44% | `cases.register` | gap from normal in the month |
| `three.DL.month.202606.early` | -27% | `cases.register` | gap from normal in the month |
| `three.DL.month.202606.late` | -35% | `cases.register` | gap from normal in the month |
| `three.DL.month.202606.middle` | -58% | `cases.register` | gap from normal in the month |
| `three.DL.month.202607.all` | -41% | `cases.register` | gap from normal in the month |
| `three.DL.month.202607.early` | -47% | `cases.register` | gap from normal in the month |
| `three.DL.month.202607.late` | -28% | `cases.register` | gap from normal in the month |
| `three.DL.month.202607.middle` | -55% | `cases.register` | gap from normal in the month |
| `three.DL.month.202608.all` | -26% | `cases.register` | gap from normal in the month |
| `three.DL.month.202608.early` | -54% | `cases.register` | gap from normal in the month |
| `three.DL.month.202608.late` | -6% | `cases.register` | gap from normal in the month |
| `three.DL.month.202608.middle` | -51% | `cases.register` | gap from normal in the month |
| `three.DL.month.202609.all` | -20% | `cases.register` | gap from normal in the month |
| `three.DL.month.202609.early` | -45% | `cases.register` | gap from normal in the month |
| `three.DL.month.202609.late` | -7% | `cases.register` | gap from normal in the month |
| `three.DL.month.202609.middle` | -36% | `cases.register` | gap from normal in the month |
| `three.DL.normal_change` | +17% | `cases.register` | July to September 2026 over the same months of 2025 |
| `three.DL.passengers_change` | +33% | `cases.register` | July to September 2026 over the same months of 2025 |
| `three.DL.people_change` | +14% | `cases.register` | July to September 2026 over the same months of 2025 |
| `three.DL.place` | 6th | `normal.review` | its place on the review by dollars from normal |
| `three.DL.sale.elsewhere_most` | 7% | `cases.sale` | the largest share at $58 to $60 on any Delta route away from Atlanta |
| `three.DL.sale.elsewhere_without` | 8 | `cases.sale` | routes away from Atlanta, not flown by Frontier, where it was 1% or more |
| `three.DL.sale.from_atlanta` | 10 | `cases.sale` | of those, the ones from Atlanta |
| `three.DL.sale.frontier_without_it` | 13 | `cases.sale` | Delta's other routes from Atlanta, no longer than those, that Frontier flew and where the fare was under 10% of early tickets |
| `three.DL.sale.gap` | -54% | `cases.sale` | gap from normal on tickets bought 22 days or more ahead, June to August 2026 |
| `three.DL.sale.gap_without` | -45% | `cases.sale` | the same without the tickets at $58 to $60 |
| `three.DL.sale.hobby` | 7% | `cases.sale` | the share at $58 to $60 from Atlanta to Houston Hobby, which Frontier didn't fly, June to August 2026 |
| `three.DL.sale.hobby_miles` | 696 | `cases.sale` | Atlanta to Houston Hobby, just past the longest of those routes |
| `three.DL.sale.miles` | 692 | `cases.sale` | the longest of those routes |
| `three.DL.sale.routes` | 10 | `cases.sale` | Delta routes where 10% or more of those tickets were at $58 to $60, June to August 2026 |
| `three.DL.sale.september` | 11% | `cases.sale` | of its tickets bought 22 days or more ahead, the share at $58 to $60, September 2026 |
| `three.DL.sale.share` | 28% | `cases.sale` | of its tickets bought 22 days or more ahead, the share at $58 to $60, June to August 2026 |
| `three.DL.sale.share_ago` | 10% | `cases.sale` | of its tickets bought 22 days or more ahead, the share at $58 to $60, July and August 2025 |
| `three.DL.sale.with_frontier` | 10 | `cases.sale` | of those, the ones Frontier sold tickets on in the same months |
| `three.DL.sale.without_frontier` | 62 | `cases.sale` | Delta's other routes from Atlanta, no longer than those, that Frontier didn't fly |
| `three.DL.sale.without_frontier_most` | 0.7% | `cases.sale` | the largest share at $58 to $60 on any of them |
| `three.DL.seats` | 191 | `cases.register` | seats on its average flight, July to September 2026 |
| `three.DL.seats_ago` | 193 | `cases.register` | the same in 2025 |
| `three.DL.test.split` | 33% | `planner.smallest` | the smallest drop in passengers a 12-week split test on that many Delta routes would find 80% of the time |
| `three.DL.test.switch` | 7% | `planner.smallest` | the smallest drop in passengers a 12-week switch test on that many Delta routes would find 80% of the time |
| `three.DL.with.DL.fare` | $235 | `cases.register` | average each way, July to September 2026 |
| `three.DL.with.DL.fare_ago` | $249 | `cases.register` | average each way, July to September 2025 |
| `three.DL.with.DL.flights` | 2,113 | `cases.register` | both directions, July to September 2026 |
| `three.DL.with.DL.flights_ago` | 1,884 | `cases.register` | both directions, July to September 2025 |
| `three.DL.with.DL.gap` | -31% | `cases.register` | July to September 2026 |
| `three.DL.with.DL.gap_ago` | -14% | `cases.register` | July to September 2025 |
| `three.DL.with.DL.normal` | $339 | `cases.register` | average normal fare, July to September 2026 |
| `three.DL.with.DL.normal_ago` | $289 | `cases.register` | average normal fare, July to September 2025 |
| `three.DL.with.DL.passengers` | 75,600 | `cases.register` | estimated, July to September 2026. A round trip counts once |
| `three.DL.with.DL.passengers_ago` | 57,000 | `cases.register` | estimated, July to September 2025. A round trip counts once |
| `three.DL.with.F9.fare` | $135 | `cases.register` | average each way, July to September 2026 |
| `three.DL.with.F9.fare_ago` | $78 | `cases.register` | average each way, July to September 2025 |
| `three.DL.with.F9.fare_change` | +73% | `cases.register` | July to September 2026 over the same months of 2025 |
| `three.DL.with.F9.flights` | 366 | `cases.register` | both directions, July to September 2026 |
| `three.DL.with.F9.flights_ago` | 234 | `cases.register` | both directions, July to September 2025 |
| `three.DL.with.F9.gap` | +2% | `cases.register` | July to September 2026 |
| `three.DL.with.F9.gap_ago` | -23% | `cases.register` | July to September 2025 |
| `three.DL.with.F9.late_change` | +108% | `cases.register` | Frontier's average late fare, July to September 2026 over the same months of 2025 |
| `three.DL.with.F9.middle_ahead` | $51 | `cases.sale` | Frontier's middle ticket bought 22 days or more ahead, July to September 2026 |
| `three.DL.with.F9.middle_ahead_ago` | $56 | `cases.sale` | Frontier's middle ticket bought 22 days or more ahead, July to September 2025 |
| `three.DL.with.F9.normal` | $131 | `cases.register` | average normal fare, July to September 2026 |
| `three.DL.with.F9.normal_ago` | $101 | `cases.register` | average normal fare, July to September 2025 |
| `three.DL.with.F9.passengers` | 23,900 | `cases.register` | estimated, July to September 2026. A round trip counts once |
| `three.DL.with.F9.passengers_ago` | 23,100 | `cases.register` | estimated, July to September 2025. A round trip counts once |
| `three.DL.with.F9.passengers_change` | +3% | `cases.register` | July to September 2026 over the same months of 2025 |
| `three.DL.with.NK.fare_ago` | $65 | `cases.register` | average each way, July to September 2025 |
| `three.DL.with.NK.flights_ago` | 500 | `cases.register` | both directions, July to September 2025 |
| `three.DL.with.NK.gap_ago` | -16% | `cases.register` | July to September 2025 |
| `three.DL.with.NK.normal_ago` | $78 | `cases.register` | average normal fare, July to September 2025 |
| `three.DL.with.NK.passengers_ago` | 51,300 | `cases.register` | estimated, July to September 2025. A round trip counts once |
| `three.MX.ahead.fare` | $80 | `cases.register` | average each way, July to September 2026 |
| `three.MX.ahead.fare_ago` | $66 | `cases.register` | average each way, July to September 2025 |
| `three.MX.ahead.gap` | -18% | `cases.register` | July to September 2026 |
| `three.MX.ahead.gap_ago` | -7% | `cases.register` | July to September 2025 |
| `three.MX.ahead.normal` | $97 | `cases.register` | average normal fare, July to September 2026 |
| `three.MX.ahead.normal_ago` | $71 | `cases.register` | average normal fare, July to September 2025 |
| `three.MX.all.fare` | $96 | `cases.register` | average each way, July to September 2026 |
| `three.MX.all.fare_ago` | $85 | `cases.register` | average each way, July to September 2025 |
| `three.MX.all.gap` | -20% | `cases.register` | July to September 2026 |
| `three.MX.all.gap_ago` | -8% | `cases.register` | July to September 2025 |
| `three.MX.all.normal` | $121 | `cases.register` | average normal fare, July to September 2026 |
| `three.MX.all.normal_ago` | $92 | `cases.register` | average normal fare, July to September 2025 |
| `three.MX.began` | May 2025 | `cases.register` | its first month with 10 flights or more on the route. The flight counts used go back to January 2024 |
| `three.MX.counted` | 71% | `cases.register` | of the people on its planes, the share on the tickets counted here, with a round trip counted both ways. Estimated from the sample |
| `three.MX.early.fare` | $85 | `cases.register` | average each way, July to September 2026 |
| `three.MX.early.fare_ago` | $61 | `cases.register` | average each way, July to September 2025 |
| `three.MX.early.gap` | -7% | `cases.register` | July to September 2026 |
| `three.MX.early.gap_ago` | -14% | `cases.register` | July to September 2025 |
| `three.MX.early.normal` | $91 | `cases.register` | average normal fare, July to September 2026 |
| `three.MX.early.normal_ago` | $72 | `cases.register` | average normal fare, July to September 2025 |
| `three.MX.fare_change` | +14% | `cases.register` | July to September 2026 over the same months of 2025 |
| `three.MX.flights_change` | +171% | `cases.register` | July to September 2026 over the same months of 2025 |
| `three.MX.full` | 86% | `cases.register` | share of its seats filled, July to September 2026 |
| `three.MX.late.fare` | $111 | `cases.register` | average each way, July to September 2026 |
| `three.MX.late.fare_ago` | $96 | `cases.register` | average each way, July to September 2025 |
| `three.MX.late.gap` | -22% | `cases.register` | July to September 2026 |
| `three.MX.late.gap_ago` | -9% | `cases.register` | July to September 2025 |
| `three.MX.late.normal` | $143 | `cases.register` | average normal fare, July to September 2026 |
| `three.MX.late.normal_ago` | $105 | `cases.register` | average normal fare, July to September 2025 |
| `three.MX.middle.fare` | $78 | `cases.register` | average each way, July to September 2026 |
| `three.MX.middle.fare_ago` | $67 | `cases.register` | average each way, July to September 2025 |
| `three.MX.middle.gap` | -20% | `cases.register` | July to September 2026 |
| `three.MX.middle.gap_ago` | -6% | `cases.register` | July to September 2025 |
| `three.MX.middle.normal` | $98 | `cases.register` | average normal fare, July to September 2026 |
| `three.MX.middle.normal_ago` | $71 | `cases.register` | average normal fare, July to September 2025 |
| `three.MX.month.202507.all` | +2% | `cases.register` | gap from normal in the month |
| `three.MX.month.202507.early` | -16% | `cases.register` | gap from normal in the month |
| `three.MX.month.202507.late` | +4% | `cases.register` | gap from normal in the month |
| `three.MX.month.202507.middle` | +2% | `cases.register` | gap from normal in the month |
| `three.MX.month.202508.all` | -4% | `cases.register` | gap from normal in the month |
| `three.MX.month.202508.early` | -23% | `cases.register` | gap from normal in the month |
| `three.MX.month.202508.late` | -2% | `cases.register` | gap from normal in the month |
| `three.MX.month.202508.middle` | -2% | `cases.register` | gap from normal in the month |
| `three.MX.month.202509.all` | -18% | `cases.register` | gap from normal in the month |
| `three.MX.month.202509.early` | -5% | `cases.register` | gap from normal in the month |
| `three.MX.month.202509.late` | -20% | `cases.register` | gap from normal in the month |
| `three.MX.month.202509.middle` | -13% | `cases.register` | gap from normal in the month |
| `three.MX.month.202510.all` | -11% | `cases.register` | gap from normal in the month |
| `three.MX.month.202510.early` | -16% | `cases.register` | gap from normal in the month |
| `three.MX.month.202510.late` | -12% | `cases.register` | gap from normal in the month |
| `three.MX.month.202510.middle` | -8% | `cases.register` | gap from normal in the month |
| `three.MX.month.202511.all` | -10% | `cases.register` | gap from normal in the month |
| `three.MX.month.202511.early` | -6% | `cases.register` | gap from normal in the month |
| `three.MX.month.202511.late` | -14% | `cases.register` | gap from normal in the month |
| `three.MX.month.202511.middle` | -5% | `cases.register` | gap from normal in the month |
| `three.MX.month.202512.all` | -15% | `cases.register` | gap from normal in the month |
| `three.MX.month.202512.early` | -12% | `cases.register` | gap from normal in the month |
| `three.MX.month.202512.late` | -16% | `cases.register` | gap from normal in the month |
| `three.MX.month.202512.middle` | -13% | `cases.register` | gap from normal in the month |
| `three.MX.month.202601.all` | -1% | `cases.register` | gap from normal in the month |
| `three.MX.month.202601.early` | -7% | `cases.register` | gap from normal in the month |
| `three.MX.month.202601.late` | -1% | `cases.register` | gap from normal in the month |
| `three.MX.month.202601.middle` | +5% | `cases.register` | gap from normal in the month |
| `three.MX.month.202602.all` | -12% | `cases.register` | gap from normal in the month |
| `three.MX.month.202602.early` | -21% | `cases.register` | gap from normal in the month |
| `three.MX.month.202602.late` | -17% | `cases.register` | gap from normal in the month |
| `three.MX.month.202602.middle` | +1% | `cases.register` | gap from normal in the month |
| `three.MX.month.202603.all` | -9% | `cases.register` | gap from normal in the month |
| `three.MX.month.202603.early` | +4% | `cases.register` | gap from normal in the month |
| `three.MX.month.202603.late` | -13% | `cases.register` | gap from normal in the month |
| `three.MX.month.202603.middle` | -6% | `cases.register` | gap from normal in the month |
| `three.MX.month.202604.all` | -16% | `cases.register` | gap from normal in the month |
| `three.MX.month.202604.early` | -9% | `cases.register` | gap from normal in the month |
| `three.MX.month.202604.late` | -18% | `cases.register` | gap from normal in the month |
| `three.MX.month.202604.middle` | -15% | `cases.register` | gap from normal in the month |
| `three.MX.month.202605.all` | -17% | `cases.register` | gap from normal in the month |
| `three.MX.month.202605.early` | -12% | `cases.register` | gap from normal in the month |
| `three.MX.month.202605.late` | -18% | `cases.register` | gap from normal in the month |
| `three.MX.month.202605.middle` | -16% | `cases.register` | gap from normal in the month |
| `three.MX.month.202606.all` | -21% | `cases.register` | gap from normal in the month |
| `three.MX.month.202606.early` | -1% | `cases.register` | gap from normal in the month |
| `three.MX.month.202606.late` | -25% | `cases.register` | gap from normal in the month |
| `three.MX.month.202606.middle` | -21% | `cases.register` | gap from normal in the month |
| `three.MX.month.202607.all` | -18% | `cases.register` | gap from normal in the month |
| `three.MX.month.202607.early` | -7% | `cases.register` | gap from normal in the month |
| `three.MX.month.202607.late` | -17% | `cases.register` | gap from normal in the month |
| `three.MX.month.202607.middle` | -22% | `cases.register` | gap from normal in the month |
| `three.MX.month.202608.all` | -22% | `cases.register` | gap from normal in the month |
| `three.MX.month.202608.early` | -5% | `cases.register` | gap from normal in the month |
| `three.MX.month.202608.late` | -24% | `cases.register` | gap from normal in the month |
| `three.MX.month.202608.middle` | -21% | `cases.register` | gap from normal in the month |
| `three.MX.month.202609.all` | -21% | `cases.register` | gap from normal in the month |
| `three.MX.month.202609.early` | -10% | `cases.register` | gap from normal in the month |
| `three.MX.month.202609.late` | -25% | `cases.register` | gap from normal in the month |
| `three.MX.month.202609.middle` | -17% | `cases.register` | gap from normal in the month |
| `three.MX.normal_change` | +31% | `cases.register` | July to September 2026 over the same months of 2025 |
| `three.MX.passengers_change` | +142% | `cases.register` | July to September 2026 over the same months of 2025 |
| `three.MX.people_change` | +192% | `cases.register` | July to September 2026 over the same months of 2025 |
| `three.MX.place` | 596th | `normal.review` | its place on the review by dollars from normal |
| `three.MX.seats` | 137 | `cases.register` | seats on its average flight, July to September 2026 |
| `three.MX.seats_ago` | 137 | `cases.register` | the same in 2025 |
| `three.MX.with.DL.fare` | $228 | `cases.register` | average each way, July to September 2026 |
| `three.MX.with.DL.fare_ago` | $192 | `cases.register` | average each way, July to September 2025 |
| `three.MX.with.DL.fare_change` | +19% | `cases.register` | July to September 2026 over the same months of 2025 |
| `three.MX.with.DL.flights` | 477 | `cases.register` | both directions, July to September 2026 |
| `three.MX.with.DL.flights_ago` | 620 | `cases.register` | both directions, July to September 2025 |
| `three.MX.with.DL.gap` | +8% | `cases.register` | July to September 2026 |
| `three.MX.with.DL.gap_ago` | +6% | `cases.register` | July to September 2025 |
| `three.MX.with.DL.normal` | $211 | `cases.register` | average normal fare, July to September 2026 |
| `three.MX.with.DL.normal_ago` | $181 | `cases.register` | average normal fare, July to September 2025 |
| `three.MX.with.DL.passengers` | 23,900 | `cases.register` | estimated, July to September 2026. A round trip counts once |
| `three.MX.with.DL.passengers_ago` | 28,500 | `cases.register` | estimated, July to September 2025. A round trip counts once |
| `three.MX.with.DL.passengers_change` | -16% | `cases.register` | July to September 2026 over the same months of 2025 |
| `three.MX.with.F9.fare` | $86 | `cases.register` | average each way, July to September 2026 |
| `three.MX.with.F9.fare_ago` | $86 | `cases.register` | average each way, July to September 2025 |
| `three.MX.with.F9.fare_change` | +0% | `cases.register` | July to September 2026 over the same months of 2025 |
| `three.MX.with.F9.flights` | 381 | `cases.register` | both directions, July to September 2026 |
| `three.MX.with.F9.flights_ago` | 274 | `cases.register` | both directions, July to September 2025 |
| `three.MX.with.F9.flights_change` | +39% | `cases.register` | July to September 2026 over the same months of 2025 |
| `three.MX.with.F9.gap` | -29% | `cases.register` | July to September 2026 |
| `three.MX.with.F9.gap_ago` | -9% | `cases.register` | July to September 2025 |
| `three.MX.with.F9.normal` | $121 | `cases.register` | average normal fare, July to September 2026 |
| `three.MX.with.F9.normal_ago` | $94 | `cases.register` | average normal fare, July to September 2025 |
| `three.MX.with.F9.passengers` | 34,000 | `cases.register` | estimated, July to September 2026. A round trip counts once |
| `three.MX.with.F9.passengers_ago` | 25,300 | `cases.register` | estimated, July to September 2025. A round trip counts once |
| `three.MX.with.F9.passengers_change` | +35% | `cases.register` | July to September 2026 over the same months of 2025 |
| `three.MX.with.MX.fare` | $96 | `cases.register` | average each way, July to September 2026 |
| `three.MX.with.MX.fare_ago` | $85 | `cases.register` | average each way, July to September 2025 |
| `three.MX.with.MX.flights` | 395 | `cases.register` | both directions, July to September 2026 |
| `three.MX.with.MX.flights_ago` | 146 | `cases.register` | both directions, July to September 2025 |
| `three.MX.with.MX.gap` | -20% | `cases.register` | July to September 2026 |
| `three.MX.with.MX.gap_ago` | -8% | `cases.register` | July to September 2025 |
| `three.MX.with.MX.normal` | $121 | `cases.register` | average normal fare, July to September 2026 |
| `three.MX.with.MX.normal_ago` | $92 | `cases.register` | average normal fare, July to September 2025 |
| `three.MX.with.MX.passengers` | 22,300 | `cases.register` | estimated, July to September 2026. A round trip counts once |
| `three.MX.with.MX.passengers_ago` | 9,200 | `cases.register` | estimated, July to September 2025. A round trip counts once |
| `three.MX.with.WN.fare` | $208 | `cases.register` | average each way, July to September 2026 |
| `three.MX.with.WN.fare_ago` | $155 | `cases.register` | average each way, July to September 2025 |
| `three.MX.with.WN.fare_change` | +34% | `cases.register` | July to September 2026 over the same months of 2025 |
| `three.MX.with.WN.flights` | 336 | `cases.register` | both directions, July to September 2026 |
| `three.MX.with.WN.flights_ago` | 350 | `cases.register` | both directions, July to September 2025 |
| `three.MX.with.WN.gap` | +12% | `cases.register` | July to September 2026 |
| `three.MX.with.WN.gap_ago` | +6% | `cases.register` | July to September 2025 |
| `three.MX.with.WN.normal` | $186 | `cases.register` | average normal fare, July to September 2026 |
| `three.MX.with.WN.normal_ago` | $146 | `cases.register` | average normal fare, July to September 2025 |
| `three.MX.with.WN.passengers` | 9,700 | `cases.register` | estimated, July to September 2026. A round trip counts once |
| `three.MX.with.WN.passengers_ago` | 15,300 | `cases.register` | estimated, July to September 2025. A round trip counts once |
| `three.MX.with.WN.passengers_change` | -37% | `cases.register` | July to September 2026 over the same months of 2025 |

## tickets

| Key | Shown as | Made by | Note |
|---|---|---|---|
| `tickets.kept` | 123,834,221 | `cli.by_route` | tickets in the clean table, every month so far |
| `tickets.kept_millions` | 124 million | `cli.by_route` | the same, rounded |

## windows

| Key | Shown as | Made by | Note |
|---|---|---|---|
| `windows.G4.early_over_middle` | +52% | `sitedata.register_same_route` | Allegiant, bought 91 or more days ahead against 22 to 90. 597 routes and months, weighted by everyone who flew |
| `windows.early.fare` | $210 | `sitedata.register_same_route` | same airline, route and month in all three windows, 28,880 of them, weighted by everyone who flew |
| `windows.early_over_middle` | 1.0% | `sitedata.register_same_route` | gap between 91 or more days ahead and 22 to 90, either way. The largest of four weightings |
| `windows.late.fare` | $308 | `sitedata.register_same_route` | same airline, route and month in all three windows, 28,880 of them, weighted by everyone who flew |
| `windows.late_over_middle` | 48% | `sitedata.register_same_route` | how much more, bought 0 to 21 days ahead against 22 to 90, weighted by everyone who flew |
| `windows.late_over_middle.least` | 42% | `sitedata.register_same_route` | the lowest of four weightings |
| `windows.late_over_middle.most` | 49% | `sitedata.register_same_route` | the highest of four weightings |
| `windows.middle.fare` | $208 | `sitedata.register_same_route` | same airline, route and month in all three windows, 28,880 of them, weighted by everyone who flew |

## workbook

| Key | Shown as | Made by | Note |
|---|---|---|---|
| `workbook.Alaska.passengers` | 5,221,810 | `workbook.rows` | Alaska, July to September 2026 |
| `workbook.Alaska.revenue` | $1,410 million | `workbook.rows` | Alaska, July to September 2026 |
| `workbook.Allegiant.passengers` | 2,658,338 | `workbook.rows` | Allegiant, July to September 2026 |
| `workbook.Allegiant.revenue` | $233 million | `workbook.rows` | Allegiant, July to September 2026 |
| `workbook.American.passengers` | 9,949,440 | `workbook.rows` | American, July to September 2026 |
| `workbook.American.revenue` | $3,037 million | `workbook.rows` | American, July to September 2026 |
| `workbook.Avelo.passengers` | 339,435 | `workbook.rows` | Avelo, July to September 2026 |
| `workbook.Avelo.revenue` | $38 million | `workbook.rows` | Avelo, July to September 2026 |
| `workbook.Breeze.passengers` | 1,337,293 | `workbook.rows` | Breeze, July to September 2026 |
| `workbook.Breeze.revenue` | $172 million | `workbook.rows` | Breeze, July to September 2026 |
| `workbook.Delta.passengers` | 10,533,323 | `workbook.rows` | Delta, July to September 2026 |
| `workbook.Delta.revenue` | $3,369 million | `workbook.rows` | Delta, July to September 2026 |
| `workbook.Frontier.passengers` | 4,556,518 | `workbook.rows` | Frontier, July to September 2026 |
| `workbook.Frontier.revenue` | $631 million | `workbook.rows` | Frontier, July to September 2026 |
| `workbook.JetBlue.passengers` | 3,501,533 | `workbook.rows` | JetBlue, July to September 2026 |
| `workbook.JetBlue.revenue` | $858 million | `workbook.rows` | JetBlue, July to September 2026 |
| `workbook.Southwest.passengers` | 11,375,698 | `workbook.rows` | Southwest, July to September 2026 |
| `workbook.Southwest.revenue` | $2,739 million | `workbook.rows` | Southwest, July to September 2026 |
| `workbook.Sun Country.passengers` | 539,955 | `workbook.rows` | Sun Country, July to September 2026 |
| `workbook.Sun Country.revenue` | $91 million | `workbook.rows` | Sun Country, July to September 2026 |
| `workbook.United.passengers` | 9,692,808 | `workbook.rows` | United, July to September 2026 |
| `workbook.United.revenue` | $3,010 million | `workbook.rows` | United, July to September 2026 |
| `workbook.checks` | 38 | `exceltools.finish` | checks on the Checks sheet, all passing |
| `workbook.compared` | 9,296 | `exceltools.prove` | numbers the workbook's formulas gave that match Python |
| `workbook.compared_routes` | 396 | `exceltools.prove` | airline routes picked in Excel to compare them |
| `workbook.marked` | 275 | `workbook.rows` | routes marked worth a look |
| `workbook.normal` | $15.49 billion | `workbook.rows` | what normal fares would have come to |
| `workbook.passengers` | 59,706,148 | `workbook.rows` | estimated passengers, July to September 2026 |
| `workbook.price_effect` | $2.43 billion | `workbook.rows` | of the change in revenue that came from fares |
| `workbook.revenue` | $15.59 billion | `workbook.rows` | what they paid, taxes included |
| `workbook.revenue_ago` | $12.80 billion | `workbook.rows` | a year earlier, on those same routes and windows |
| `workbook.revenue_matched` | $15.22 billion | `workbook.rows` | of that, on routes and windows that also have a fare from a year earlier |
| `workbook.routes` | 4,538 | `workbook.rows` | airline routes in the workbook |
| `workbook.rows` | 12,518 | `workbook.rows` | fares by airline, route and window |
