import json
from fastapi import HTTPException, status
from src.schemas.substance import Substance


def load_all_substances() -> dict[str, Substance]:
    with open("data/substances.json", "r") as f:
        substances: list[Substance] = json.load(f)

    return {
        substance["id"]: Substance(**substance) for substance in substances
    }


SUBSTANCES_DCT: dict[str, Substance] = load_all_substances()


def get_all_substances(*, limit: int | None = None, offset: int = 0) -> list[Substance]:
    substances_list = list(SUBSTANCES_DCT.values())
    return substances_list[offset:offset + limit] if limit is not None else substances_list[offset:]

def get_substance_by_id(*, substance_id: str):
    substance = SUBSTANCES_DCT.get(substance_id)

    if substance is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Substance of id '{substance_id}' not found")
    return substance

def search_substances_by_name(*, q: str) -> list[Substance]:
    found_substances = []
    for substance in SUBSTANCES_DCT.values():
        for name in substance.names:
            if q.lower() in name.lower():
                found_substances.append(substance)
                break
    return found_substances
