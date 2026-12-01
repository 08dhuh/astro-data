from sqlmodel import SQLModel, Field
from typing import Optional

class Galaxy(SQLModel, table=True):
    pk: Optional[int] = Field(default=None, primary_key=True)
    galaxy_id: str = Field(unique=True, index=True)
    ra: str
    dec: str
    z: Optional[float] = None
    rv: Optional[float] = None
    flux_b: Optional[float] = None

class GalaxySpectrum(SQLModel, table=True):
    pk: Optional[int] = Field(default=None, primary_key=True)
    galaxy_pk: int = Field(foreign_key="galaxy.pk")
    wavelength: float
    intensity: float

class ReferenceLine(SQLModel, table=True):
    pk: Optional[int] = Field(default=None, primary_key=True)
    type: str
    wavelength: float
    label: str