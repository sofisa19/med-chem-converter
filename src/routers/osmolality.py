from fastapi import APIRouter

from src.schemas.concentration import ConcentrationUnit
from src.schemas.osmolality import OsmolalityResponse
from src.services import osmolality_service


router = APIRouter(prefix="/osmolality", tags=["osmolality"])

@router.get("/", response_model=OsmolalityResponse)
def get_osmolality_and_tonicity(
    solution_substance_id: str,
    concentration_value: float,
    concentration_unit: ConcentrationUnit
) -> OsmolalityResponse:
    return osmolality_service.calculate_osmolality_and_tonicity(
        substance_id=solution_substance_id,
        concentration_value=concentration_value,
        concentration_unit=concentration_unit
    )