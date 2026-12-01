from sqlmodel import Session, select
from galaxy_spectra.galaxy_loader import load_galaxy_table, load_galaxy_spectra, load_reference_lines
from galaxy_spectra.config import GALAXY_TABLE_COLUMNS, GALAXY_SPECTRA_COLUMNS, REFERENCE_LINES_COLUMNS
from schema.source_check import has_columns
from schema.database import engine

from schema.spectra_models import Galaxy, GalaxySpectrum, ReferenceLine


def insert_galaxies():
    try:
        with Session(engine) as session:
            existing_entry = session.exec(select(Galaxy)).first()
            if existing_entry:
                print("Galaxy data already exists. Skipping insert.")
                return

            df = load_galaxy_table()
            if not has_columns(df, GALAXY_TABLE_COLUMNS):
                print("No valid local galaxy table. Skipping insert.")
                return

            galaxy_records = [
                Galaxy(
                    galaxy_id=row["id"],
                    ra=row["ra"],
                    dec=row["dec"],
                    z=row["z"],
                    rv=row["rv"],
                    flux_b=row["flux_b"]
                )
                for _, row in df.iterrows()
            ]
            session.add_all(galaxy_records)
            session.commit()
            print(f"Inserted {len(galaxy_records)} galaxy records.")
    except Exception as e:
        print(f"Error: {e}")


def insert_galaxy_spectra():
    try:
        with Session(engine) as session:
            existing_entry = session.exec(select(GalaxySpectrum)).first()
            if existing_entry:
                print("Galaxy spectra already exist. Skipping insert.")
                return

            galaxies = session.exec(select(Galaxy)).all()
            if not galaxies:
                print("No galaxies found. Skipping insert.")
                return

            df = load_galaxy_spectra()
            if not has_columns(df, GALAXY_SPECTRA_COLUMNS):
                print("No valid local galaxy spectra file. Skipping insert.")
                return

            for galaxy in galaxies:
                spectrum_df = df[df['galaxy_id'] == galaxy.galaxy_id]
                spectrum_records = [
                    GalaxySpectrum(
                        galaxy_pk=galaxy.pk,
                        wavelength=row["wavelength"],
                        intensity=row["intensity"]
                    )
                    for _, row in spectrum_df.iterrows()
                ]
                session.add_all(spectrum_records)
                session.commit()
                print(f'Inserted {len(spectrum_records)} spectrum records for galaxy {galaxy.galaxy_id}')
    except Exception as e:
        print(f'Error inserting: {e}')


def insert_reference_lines():
    try:
        with Session(engine) as session:
            existing_entry = session.exec(select(ReferenceLine)).first()
            if existing_entry:
                print("Reference line data already exists. Skipping insert.")
                return

            df = load_reference_lines()
            if not has_columns(df, REFERENCE_LINES_COLUMNS):
                print("No valid local reference lines file. Skipping insert.")
                return

            line_records = [
                ReferenceLine(
                    type=row["type"],
                    wavelength=row["wavelength"],
                    label=row["label"]
                )
                for _, row in df.iterrows()
            ]
            session.add_all(line_records)
            session.commit()
            print(f"Inserted {len(line_records)} reference line records.")
    except Exception as e:
        print(f"Error: {e}")