# Write your MySQL query statement below
with cte as (
    select
        player_id,
        event_date,
        lead(event_date) over (partition by player_id order by event_date) as next_login,
        min(event_date) over (partition by player_id) as first_login
    from Activity
)
select
    round(
        sum(
            case
                when datediff(next_login, first_login) = 1 then 1
                else 0
            end
        ) / count(player_id)
    , 2) as fraction
from cte
where event_date = first_login