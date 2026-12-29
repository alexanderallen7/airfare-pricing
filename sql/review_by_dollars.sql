-- Which routes are furthest from what similar routes cost, in dollars?
--
-- What people paid from July to September 2026, less what the normal fares would have come to. The file is a 40%
-- sample, so one ticket stands for 2.5. A route needs 200 tickets, and an airline needs 50 routes that have them.

with routes as (
    select
        airline, airport_1, airport_2,
        sum(passengers) as tickets,
        sum(passengers * fare) as paid,
        sum(passengers * normal_fare) as normal
    from normal_fares
    where month between 202607 and 202609
    group by airline, airport_1, airport_2
    having sum(passengers) >= 200
),
big_enough as (
    select airline from routes group by airline having count(*) >= 50
)
select
    row_number() over (order by abs(paid - normal) desc) as place,
    name as airline, airport_1, airport_2,
    paid / tickets as fare,
    normal / tickets as normal_fare,
    paid / normal - 1 as gap,
    2.5 * (paid - normal) as dollars_from_normal
from routes
join big_enough using (airline)
join airlines using (airline)
qualify place <= 100
order by place;
