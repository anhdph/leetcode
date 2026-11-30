# Write your MySQL query statement below
/* Write your T-SQL query statement below */
with cte as (
    select users_id from Users where banned = 'Yes'
)
select
    request_at as Day,
    round(
        sum(
            case
                when status like 'cancelled%' then 1
                else 0
            end
        ) / count(request_at)
    , 2) as "Cancellation Rate"
from Trips
where client_id not in (select users_id from cte)
    and driver_id not in (select users_id from cte)
    and request_at between "2013-10-01" and "2013-10-03"
group by request_at