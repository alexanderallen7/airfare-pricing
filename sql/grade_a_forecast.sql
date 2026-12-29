-- How far off was the forecast, next to two simple guesses?
--
-- The miss is the average of how far each forecast was from the real fare, as a share of the real fare, counting every
-- passenger once. A fare is graded if at least 50 tickets were sold at it. The guesses are last month's fare, and last
-- month's fare moved by what the airline's fares did a year earlier. The second one needs a year of tickets first, so it
-- starts in August, and it's left blank on any row where some fares don't have it. Otherwise the nine-month row would
-- set its two months against everyone else's nine.

with graded as (
    select month, passengers, fare, forecast, last_month, moved
    from forecasts
    join fares using (month, airline, airport_1, airport_2, bought)
    where month between 202601 and 202609 and passengers >= 50
),
periods as (                                                                -- each month, and the two totals the write-up uses
    select distinct month::varchar as period, month as first_month, month as last_month_in from graded
    union all values ('August and September', 202608, 202609), ('all nine months', 202601, 202609)
)
select
    period,
    count(*) as fares_graded,
    sum(passengers * abs(forecast / fare - 1)) / sum(passengers) as forecast_missed_by,
    sum(passengers * abs(last_month / fare - 1)) / sum(passengers) as last_months_fare_missed_by,
    if(count(moved) = count(*), sum(passengers * abs(moved / fare - 1)) / sum(passengers), null) as moved_fare_missed_by
from periods
join graded on graded.month between periods.first_month and periods.last_month_in
group by period
order by period;
