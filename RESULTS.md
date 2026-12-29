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
| `late.others` | 11 | `report.register_windows` | airlines other than Allegiant |
| `late.others_high` | 70% | `report.register_windows` | the largest |
| `late.others_low` | 28% | `report.register_windows` | the smallest of their gaps |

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
