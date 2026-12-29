# The queries

Six questions this project asks, each answered in one DuckDB query. I wrote them separately from the Python that made the published numbers, and a test runs every one on the real tickets and compares it with [RESULTS.md](../RESULTS.md).

Only the first query starts from the raw tickets, and it rebuilds the whole fares table. The others start from tables the Python made, so they check the sums, the rankings and the rules, and they take the forecasts and the normal fares as given. Whether those are any good is what the [forecast test](../docs/details.md#how-well-it-did-in-the-test) is for.

| Query | What it answers | What it starts from |
|---|---|---|
| [fares_table.sql](fares_table.sql) | What people paid, by airline, route, booking window and month | The raw ticket files |
| [late_against_early.sql](late_against_early.sql) | How much more people pay when they buy in the last three weeks | The fares table |
| [review_by_dollars.sql](review_by_dollars.sql) | Which routes are furthest from normal, in dollars | Fares with the Python's normal fares |
| [routes_entered_or_left.sql](routes_entered_or_left.sql) | Which routes an airline started or stopped flying, and whether it was only the season | The fares table, flight counts, and a list of which airline sold tickets on each small jet |
| [grade_a_forecast.sql](grade_a_forecast.sql) | How far off the forecast was, next to two simple guesses | The fares table and the Python's forecasts |
| [three_routes.sql](three_routes.sql) | What every airline charged on the three routes the site works through | Fares with the Python's normal fares |

[setup.sql](setup.sql) gives the files names, so each query reads from `tickets`, `fares`, `normal_fares`, `forecasts`, `flights` and `sellers`. The months in the queries are fixed, because they answer questions about July 2025 to September 2026.

`python -m fares sql` runs all six, shows the first rows of each and compares them with the registry. It needs the ticket files and the tables built from them, which aren't in the repository. A second set of tests runs the queries on a few made-up tickets, with answers worked out by hand, so those run anywhere.
