import os
from dotenv import load_dotenv


load_dotenv()

BASE_DIR =  os.path.dirname(os.path.abspath(__file__))


DATA_DIR = os.path.join(BASE_DIR, "..", "..", "..", "data_source", "hubble_redshift")
GALAXY_TABLE_FILE = os.path.join(DATA_DIR, "galaxies.csv")
GALAXY_SPECTRA_FILE = os.path.join(DATA_DIR, "spectra.csv")
REFERENCE_LINES_FILE = os.path.join(DATA_DIR, "reference_lines.csv")
GALAXY_TABLE_COLUMNS = ['id', 'ra', 'dec', 'z', 'rv', 'flux_b']
GALAXY_SPECTRA_COLUMNS = ['galaxy_id', 'wavelength', 'intensity']
REFERENCE_LINES_COLUMNS = ['type', 'wavelength', 'label']

FALLBACK_SP_DIR = os.path.join(DATA_DIR, "fallback_sp")
FALLBACK_SP_GLOB_PATTERN = f"{FALLBACK_SP_DIR}\\*.sp"

GL_IDENTIFIERS = [
    "NGC 1357",
    "NGC 1832",
    "NGC 2276",
    "NGC 2775",
    "NGC 2903",
    "NGC 3034",
    "NGC 3147",
    "NGC 3227",
    "NGC 3245",
    "NGC 3310",
    "NGC 3368",
    "NGC 3471",
    "NGC 3516",
    "NGC 3623",
    "NGC 3627",
    "NGC 3941",
    "NGC 4472",
    "NGC 4631",
    "NGC 4775",
    "NGC 5248",
    "NGC 5548",
    "NGC 5866",
    "NGC 6181",
    "NGC 6217",
    "NGC 6643",
    "NGC 6764",
    "NGC 7469"
]