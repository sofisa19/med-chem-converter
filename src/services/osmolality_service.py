from src.schemas.concentration import ConcentrationUnit
from src.schemas.osmolality import OsmolalityResponse, Tonicity
from src.services.substance_service import get_substance_by_id
from src.services.concentration_service import convert_concentration


def calculate_osmolality_and_tonicity(*,
                         substance_id: str, 
                         concentration_value: float, 
                         concentration_unit: ConcentrationUnit) -> OsmolalityResponse:
    substance = get_substance_by_id(substance_id=substance_id)
    i = substance.vanthoff_factor
    c = convert_concentration(substance_id=substance_id, from_unit=concentration_unit, to_unit=ConcentrationUnit.mol_l, value=concentration_value)

    osmolality = i * c

    if osmolality < 0.250:
        tonicity = Tonicity.hypotonic
    elif osmolality  < 0.310:
        tonicity = Tonicity.isotonic
    else:
        tonicity = Tonicity.hypertonic

    return {
        "osmolality": osmolality,
        "tonicity": tonicity
    }