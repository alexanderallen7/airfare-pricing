-- What did people pay, by airline, route, booking window and month?
--
-- This turns the government's ticket files into the table everything else here is built on. It keeps nonstop trips on
-- one airline: a one-way ticket at its price, and a round trip at half of it.

with trips as (
    select
        RpYear::int * 100 + RpMonth as month,
        airline_code(MktCarrier_1) as airline,
        least(airport_code(Apt_1), airport_code(Apt_2)) as airport_1,
        greatest(airport_code(Apt_1), airport_code(Apt_2)) as airport_2,
        booking_window(PurWinGrp) as bought,
        TotalAmt / CouponSeg as fare,
        CouponSeg = 1 as one_way
    from tickets
    where (CouponSeg = 1
           or (CouponSeg = 2 and Apt_1 = Apt_3 and airline_code(MktCarrier_1) = airline_code(MktCarrier_2)))
      and coalesce(trim(ViaApt_1), '') = ''                                 -- no stop on the way out
      and (CouponSeg = 1 or coalesce(trim(ViaApt_2), '') = '')              -- or on the way back
      and TotalAmt / CouponSeg >= 15                                        -- cheaper than that is probably award travel
      and (TotalAmt - TaxAmt) / CouponSeg >= 1                              -- flight passes and companion tickets
      and DollarCred is distinct from 0                                     -- the file marks these, mostly very expensive tickets
)
select
    month, airline, airport_1, airport_2, bought,
    count(*) as passengers,
    avg(fare) as average_fare,
    avg(one_way::int) as one_way_share
from trips
where bought is not null
group by all
order by month, airline, airport_1, airport_2, bought;
