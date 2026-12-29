-- Names for the files the queries read. `python -m fares sql` fills in the paths and runs this first.
-- Months are written as 202609. Airports are in alphabetical order, so airport_1 to airport_2 covers both directions.

-- Hawaiian's tickets were filed under Alaska's code from January 2026, and Palm Beach's code changed in August 2026.
create or replace macro airline_code(x) as case trim(x) when 'HA' then 'AS' else trim(x) end;
create or replace macro airport_code(x) as case trim(x) when 'PBI' then 'DJT' else trim(x) end;
create or replace macro booking_window(x) as case trim(x) when '21AP' then '0 to 21 days' when '2290' then '22 to 90 days' when '91UP' then '91 days or more' end;

-- The government's ticket files, the newest release of each month. One row is one passenger.
create or replace view tickets as
select * from read_parquet(getvariable('tickets'));

-- The average fare for each airline, route, booking window and month. This is the table the Python built from the
-- tickets. fares_table.sql builds it again, and a test checks that every fare is the same.
create or replace view fares as
select month, airline, a as airport_1, b as airport_2, booking_window(win) as bought, pax as passengers, fare
from read_parquet(getvariable('fares'));

-- The same fares with a normal fare beside each: what the airline tends to charge on similar routes, from the Python's
-- model, which never saw the route.
create or replace view normal_fares as
select month, airline, a as airport_1, b as airport_2, booking_window(win) as bought, pax as passengers, fare, trees as normal_fare
from read_parquet(getvariable('normal_fares'));

-- The nine-month test: each forecast, made only from what was public before that month's tickets came out.
create or replace view forecasts as
select month, airline, a as airport_1, b as airport_2, booking_window(win) as bought, regression as forecast, last_month, moved
from read_parquet(getvariable('forecasts'));

-- Flights by the airline that operated them (T-100), and which airline sold the tickets on each one.
create or replace view flights as
select month, operator, least(airport_code(a), airport_code(b)) as airport_1, greatest(airport_code(a), airport_code(b)) as airport_2, flights, seats
from read_parquet(getvariable('flights'));

create or replace view sellers as
select distinct a as airport_1, b as airport_2, airline, operator
from read_parquet(getvariable('sellers'));

create or replace table airlines as
select * from (values ('AA', 'American'), ('AS', 'Alaska'), ('B6', 'JetBlue'), ('DL', 'Delta'), ('F9', 'Frontier'), ('G4', 'Allegiant'),
                      ('MX', 'Breeze'), ('NK', 'Spirit'), ('SY', 'Sun Country'), ('UA', 'United'), ('WN', 'Southwest'), ('XP', 'Avelo')) as t (airline, name);
