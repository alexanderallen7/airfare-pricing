-- What did every airline charge on three routes, this summer and last, next to its normal fare?
--
-- These are the routes worked through on the site: Atlanta to Detroit, New York JFK to Los Angeles, and Orlando to
-- Raleigh-Durham. Each average needs at least 50 tickets. The file has 40% of all tickets, so one stands for 2.5, and
-- these are nonstop tickets only. People connecting to another flight aren't in them.

with summers as (
    select
        airport_1, airport_2, airline, month // 100 as year,
        sum(passengers) as tickets,
        sum(passengers * fare) / sum(passengers) as fare,
        sum(passengers * fare) / sum(passengers * normal_fare) - 1 as gap
    from normal_fares
    where (airport_1, airport_2) in (('ATL', 'DTW'), ('JFK', 'LAX'), ('MCO', 'RDU'))
      and month % 100 between 7 and 9
    group by all
    having sum(passengers) >= 50
)
select
    airport_1, airport_2, name as airline, year,
    2.5 * tickets as nonstop_tickets,
    tickets / sum(tickets) over last_year - 1 as change_in_tickets,
    fare,
    fare - sum(fare) over last_year as change_in_fare,
    gap as gap_from_normal
from summers
join airlines using (airline)
window last_year as (partition by airport_1, airport_2, airline order by year range between 1 preceding and 1 preceding)
order by airport_1, airport_2, airline, year;
