import pandas as pd

def find_investments(insurance: pd.DataFrame) -> pd.DataFrame:

    dup_tiv_2015 = insurance['tiv_2015'].duplicated(keep=False)
    unique_city = ~insurance.duplicated(subset=['lat', 'lon'], keep=False)

    insurance = insurance[dup_tiv_2015 & unique_city]['tiv_2016'].sum().round(2)

    return pd.DataFrame({'tiv_2016': [insurance]})