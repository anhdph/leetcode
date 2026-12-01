import pandas as pd

def gameplay_analysis(activity: pd.DataFrame) -> pd.DataFrame:

    activity = activity.sort_values(by=['player_id', 'event_date'])

    activity['first_login'] = activity.groupby('player_id')['event_date'].transform('min')
    activity['next_login'] = activity.groupby('player_id')['event_date'].shift(-1)

    fraction = round(
        len(
            activity[(activity['next_login'] - activity['first_login']).dt.days == 1]
        ) / len(activity['player_id'].unique())
    , 2)

    return pd.DataFrame({'fraction': [fraction]})