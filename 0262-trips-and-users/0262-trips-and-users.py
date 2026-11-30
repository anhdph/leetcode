import pandas as pd

def trips_and_users(trips: pd.DataFrame, users: pd.DataFrame) -> pd.DataFrame:

    df = trips[
        (trips['client_id'].isin(users['users_id'][users['banned'] == 'No'])) &
        (trips['driver_id'].isin(users['users_id'][users['banned'] == 'No'])) &
        (trips['request_at'].between("2013-10-01", "2013-10-03"))
    ][['request_at', 'status']]

    total = df.groupby('request_at').count().reset_index()
    cancelled = df[df['status'].str.contains('cancelled')].groupby('request_at').count().reset_index()

    result = pd.merge(
        total,
        cancelled,
        on='request_at',
        how='outer'
    ).fillna(0)

    result['rate'] = (result['status_y'] / result['status_x']).round(2)

    result = result[['request_at', 'rate']]
    result.columns = ['Day', 'Cancellation Rate']

    return result