import os
import pandas as pd
from stellar_isochrones.config import CLUSTER_TABLE_FILE, CLUSTER_UBV_FILE

def load_cluster_table(filepath:str=CLUSTER_TABLE_FILE) -> pd.DataFrame:
    if not os.path.exists(filepath):
        return pd.DataFrame()
    return pd.read_csv(filepath)

def load_cluster_ubv(filepath:str=CLUSTER_UBV_FILE) -> pd.DataFrame:
    if not os.path.exists(filepath):
        return pd.DataFrame()
    return pd.read_csv(filepath)