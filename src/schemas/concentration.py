from enum import Enum
from pydantic import BaseModel


class ConcentrationUnit(str, Enum):
    none = "-"
    percent = "%"
    promile = "‰"
    mmol_l = "mmol/l"
    umol_l = "umol/l"
    mol_l = "mol/l"
    mg_l = "mg/l"
    g_l = "g/l"
    mg_dl = "mg/dl"


class ConversionResult(BaseModel):
    result: float
    unit: ConcentrationUnit
