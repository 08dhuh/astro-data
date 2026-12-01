import pandas as pd
import os
from stellar_isochrones.config import ISOCHRONE_TABLE_FILE

#Y = Y_primordial + del_Y/del_Z * Z

#	Isochrone	Z = 0.00100		Age = 	6.310e+07 yr
# log(age/yr)	M_ini   	M_act	logL/Lo	logTe	logG	Mbol 	Mu 	Mb 	Mv 	Mr 	Mi 	Mj 	Mh 	Mk 	Flum
# class Isochrone(SQLModel, table=True):
#     id: Optional[int] = Field(default=None, primary_key=True)
#     Z: float
#     log_age: float
#     Mv: float
#     b_v:float
#     extra_columns: Optional[str] = Non

# default file schema conversion table : Z -> Z
# log(age/yr) -> log_age
# Mv ->  Mv
# B-V -> b_v

def load_isochrone_table(filepath:str=ISOCHRONE_TABLE_FILE) -> pd.DataFrame:
    if not os.path.exists(filepath):
        return pd.DataFrame()
    return pd.read_csv(filepath)

def read_isochrones():
    #abstract method to read isochrone data from external resources
    raise NotImplementedError("This method must be implemented for external resource loading.")


