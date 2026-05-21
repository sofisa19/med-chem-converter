from src.schemas.concentration import ConcentrationUnit
from src.services.substance_service import get_substance_by_id


def convert_concentration(*, substance_id: str, 
                                from_unit: ConcentrationUnit,
                                to_unit: ConcentrationUnit, 
                                value: float):
    substance = get_substance_by_id(substance_id=substance_id)
    molar_mass = substance.molar_mass

    # convert to mol/l from starting units
    if from_unit == "-": 
        mol_l = value * 1000 / molar_mass
    if from_unit == "mol/l":
        mol_l = value
    elif from_unit == "mmol/l":
        mol_l = value / 1000
    elif from_unit == "umol/l":
        mol_l = value / 1_000_000
    elif from_unit == "mg/l":
        mol_l = value / 1000 / molar_mass
    elif from_unit == "g/l":
        mol_l = value / molar_mass
    elif from_unit == "mg/dl":
        mol_l = value / molar_mass / 100
    elif from_unit == "%":
        mol_l = value * 10 / molar_mass
    elif from_unit == "‰":
        mol_l = value / molar_mass

    # convert to g/l
    g_l = mol_l * molar_mass

    # convert to to_unit
    if to_unit == "mol/l":
        result = mol_l
    elif to_unit == "mmol/l":
        result = mol_l * 1000
    elif to_unit == "umol/l":
        result = mol_l * 1_000_000
    elif to_unit == "mg/l":
        result = g_l * 1000
    elif to_unit == "g/l":
        result = g_l
    elif to_unit == "mg/dl":
        result = g_l * 100
    elif to_unit == "%":
        result = g_l / 10
    elif to_unit == "‰":
        result = g_l
    return result
