from fastapi import APIRouter

from src.schemas.concentration import ConcentrationUnit, ConversionResult
from src.services.concentration_service import convert_concentration


router = APIRouter(prefix="/concentration", tags=["concentration"])

@router.get("/units", response_model=list[ConcentrationUnit])
def get_concentration_units() -> list[ConcentrationUnit]:
    return list(ConcentrationUnit)

@router.get("/convert", response_model=ConversionResult)
def convert_concentration(
    substance_id: str,
    from_unit: ConcentrationUnit = "mmol/l",
    to_unit: ConcentrationUnit = "mg/dl",
    value: float = 5.0):

    result = convert_concentration(substance_id=substance_id, 
                                         from_unit=from_unit, 
                                         to_unit=to_unit, 
                                         value=value)

    return {"result": result, "unit": to_unit}

