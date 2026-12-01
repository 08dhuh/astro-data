from sqlmodel import create_engine

import os

#TODO: .env
BASE_DIR = os.path.dirname(os.path.abspath(__file__))  
DATABASE_PATH = os.path.join(BASE_DIR, "..", "data_build", "database.db")
DATABASE_URL = f"sqlite:///{DATABASE_PATH}"
# DATABASE_URL = "sqlite:///./database.db"
engine = create_engine(DATABASE_URL, echo=False)

#print(f"DEBUG: Using database at {DATABASE_URL}")  #TODO: centralised logging
