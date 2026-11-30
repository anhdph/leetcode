import pandas as pd

def trips_and_users(trips: pd.DataFrame, users: pd.DataFrame) -> pd.DataFrame:

    df = trips[
        (trips['client_id'].isin(users['users_id'][users['banned'] == 'No'])) &
        (trips['driver_id'].isin(users['users_id'][users['banned'] == 'No'])) &
        (trips['request_at'].between("2013-10-01", "2013-10-03"))
    ][['request_at', 'status']]

    df = df.groupby('request_at').agg(
        total=('status', 'count'),
        cancelled=(
            'status',
            lambda x: x.str.contains('cancelled').sum()
        )
    ).reset_index()

    df['rate'] = (df['cancelled'] / df['total']).round(2)

    df = df[['request_at', 'rate']]
    df.columns = ['Day', 'Cancellation Rate']

    return df