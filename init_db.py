import os, argparse
from sqlmodel import SQLModel
from schema.database import engine, DATABASE_PATH

from services.hr_ingestion_service import (
    insert_isochrone_data,
    insert_zams_data,
    insert_star_clusters,
    insert_cluster_ubv_data
)
from services.hubble_ingestion_service import (
    insert_galaxies,
    insert_galaxy_spectra,
    insert_reference_lines
)

def setup_db(fresh=False):
    try:
        os.makedirs(os.path.dirname(DATABASE_PATH), exist_ok=True)
        if fresh:
            SQLModel.metadata.drop_all(engine)
        SQLModel.metadata.create_all(engine)
        print("Inserting initial data...")
        insert_isochrone_data()
        insert_zams_data()
        insert_star_clusters()
        print("Database populated successfully.")
    except Exception as e:
        print(f"Error: {e}")
        raise e

def setup_ubv_db():
    try:
        print("Fetching and inserting ubv data for every cluster...")
        insert_cluster_ubv_data()
        print("UBV data population successful.")
    except Exception as e:
        print(f"Error: {e}")
        raise e

def setup_hubble_db():
    try:
        print("Inserting hubble redshift data...")
        insert_galaxies()
        insert_galaxy_spectra()
        insert_reference_lines()
        print("Hubble redshift data population successful.")
    except Exception as e:
        print(f"Error: {e}")
        raise e

def main():
    parser = argparse.ArgumentParser(description="Setup the database and populate it with initial data into the designated folder.")
    parser.add_argument("--fresh", action="store_true", help="Drop and recreate the database tables")

    args = parser.parse_args()
    setup_db(fresh=args.fresh)
    setup_ubv_db()
    setup_hubble_db()

if __name__ == '__main__':
    main()
