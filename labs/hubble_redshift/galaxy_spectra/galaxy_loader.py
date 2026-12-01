import os
import pandas as pd
from galaxy_spectra.config import GALAXY_TABLE_FILE, GALAXY_SPECTRA_FILE, REFERENCE_LINES_FILE

def load_galaxy_table(filepath:str=GALAXY_TABLE_FILE) -> pd.DataFrame:
    if not os.path.exists(filepath):
        return pd.DataFrame()
    return pd.read_csv(filepath)

def load_galaxy_spectra(filepath:str=GALAXY_SPECTRA_FILE) -> pd.DataFrame:
    if not os.path.exists(filepath):
        return pd.DataFrame()
    return pd.read_csv(filepath)

def load_reference_lines(filepath:str=REFERENCE_LINES_FILE) -> pd.DataFrame:
    if not os.path.exists(filepath):
        return pd.DataFrame()
    return pd.read_csv(filepath, keep_default_na=False)