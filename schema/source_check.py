import pandas as pd

def has_columns(df:pd.DataFrame, columns:list) -> bool:
    return not df.empty and all(col in df.columns for col in columns)