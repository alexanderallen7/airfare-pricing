-- How much more do people pay when they buy in the last three weeks?
--
-- Each airline's late fare is set next to its own fare 22 to 90 days ahead, on the same route in the same month, so a
-- different mix of routes can't be the reason for a gap. Both sides need at least 50 tickets. July 2025 to September 2026.

with late as (
    select * from fares where bought = '0 to 21 days' and passengers >= 50 and month <= 202609
),
earlier as (
    select * from fares where bought = '22 to 90 days' and passengers >= 50
)
select
    airlines.name as airline,
    count(*) as routes_and_months,
    sum(late.passengers * late.fare) / sum(late.passengers * earlier.fare) - 1 as late_buyers_paid_more,
    avg((late.fare < earlier.fare)::int) as share_where_late_was_cheaper
from late
join earlier using (month, airline, airport_1, airport_2)
join airlines using (airline)
group by airlines.name
order by late_buyers_paid_more desc;
