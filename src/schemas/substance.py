from pydantic import BaseModel


class Substance(BaseModel):
    id: str
    names: list[str]
    formula: str
    molar_mass: float
    density: float | None = None
    osmotic_coefficient: float | None = None
    vanthoff_factor: int
    