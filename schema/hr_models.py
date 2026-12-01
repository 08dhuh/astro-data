from sqlmodel import SQLModel, Field
from typing import Optional


class StarCluster(SQLModel, table=True):
    pk: Optional[int] = Field(default=None, primary_key=True)
    cluster_id: str = Field(unique=True, index=True)
    name: str
    star_count: int
    reddening: Optional[float] = None #E(B-V)
    fe_h: Optional[float] = None #[Fe/H]
    distance_pc: Optional[float] = None #distance in parsecs
    log_age: Optional[float] = None #log age in years

class ClusterUBV(SQLModel, table=True):
    pk: Optional[int] = Field(default=None, primary_key=True)
    cluster_pk: int = Field(foreign_key="starcluster.pk")
    Mv: float #Apparent V-band magnitude
    b_v: float  #B-V colour index


class ZAMS(SQLModel, table=True):
    pk: Optional[int] = Field(default=None, primary_key=True)
    b_v: float
    Mv: float

class Isochrone(SQLModel, table=True):
    pk: Optional[int] = Field(default=None, primary_key=True)
    Z: float
    log_age: float
    Mv: float
    b_v:float
    #extra_columns: Optional[str] = None #JSON-encoded, optional columns

