import pandas as pd

def employee_bonus(employee: pd.DataFrame, bonus: pd.DataFrame) -> pd.DataFrame:
    df = pd.merge(
        employee[['empId', 'name']],
        bonus[['empId', 'bonus']],
        on='empId',
        how='left'
    )
    
    return df[
        (df['bonus'].isna()) | (df['bonus'] < 1000)
    ][['name', 'bonus']]