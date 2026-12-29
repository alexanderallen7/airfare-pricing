-- Which routes did an airline start or stop flying, and was it only the season?
--
-- An airline is on a route in a month with at least 100 tickets. It entered if it was missing for three months and then
-- there for three, and it left if it was the other way around. Flight counts from the same three months a year earlier
-- say whether that happens every year. Spirit is left out, because it shut down.
--
-- Two rules to know about, both the same as in the Python: even one flight a year earlier counts as flying the route,
-- and a small jet's flights count for every airline that sold tickets on them.

with monthly as (
    select airline, airport_1, airport_2, month, sum(passengers) >= 100 as on_route
    from fares
    where airport_1 <> airport_2
    group by airline, airport_1, airport_2, month
),
every_month as (                                                            -- a row for the months it was missing, too
    select airline, airport_1, airport_2, month, coalesce(on_route, false) as on_route
    from (select distinct airline, airport_1, airport_2 from monthly)
    cross join (select distinct month from monthly)
    left join monthly using (airline, airport_1, airport_2, month)
),
around as (
    select *,
        bool_or(on_route) over before as any_before, bool_and(on_route) over before as all_before,
        bool_or(on_route) over after as any_after, bool_and(on_route) over after as all_after
    from every_month
    window before as (partition by airline, airport_1, airport_2 order by month rows between 3 preceding and 1 preceding),
           after as (partition by airline, airport_1, airport_2 order by month rows between current row and 2 following)
),
changes as (
    select airline, airport_1, airport_2, month, if(all_after, 'entered', 'left') as what
    from around
    where month between 202510 and 202607 and airline <> 'NK'
      and ((all_after and not any_before) or (all_before and not any_after))
),
year_earlier as (                                                           -- its own flights, or a small jet's it sold tickets on
    select changes.*, exists (
        select 1 from flights
        where flights.airport_1 = changes.airport_1 and flights.airport_2 = changes.airport_2 and flights.seats > 0
          and datediff('month', strptime(changes.month::varchar, '%Y%m'), strptime(flights.month::varchar, '%Y%m')) between -12 and -10
          and (flights.operator = changes.airline or flights.operator in (
                select operator from sellers
                where sellers.airline = changes.airline and sellers.airport_1 = changes.airport_1 and sellers.airport_2 = changes.airport_2))
        ) as flew_a_year_earlier
    from changes
)
select
    month, airline, airport_1, airport_2, what,
    case when what = 'entered' and flew_a_year_earlier then 'back for the season'
         when what = 'entered' then 'new'
         when flew_a_year_earlier then 'for good'
         else 'gone for the season' end as kind
from year_earlier
order by month, airline, airport_1, airport_2;
