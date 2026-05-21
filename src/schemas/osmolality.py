from enum import Enum
from pydantic import BaseModel


class Tonicity(str, Enum):
    hypotonic = "hypotonic"
    isotonic = "isotonic"
    hypertonic = "hypertonic"


class OsmolalityResponse(BaseModel):
    osmolality: float
    tonicity: Tonicity
