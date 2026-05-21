from fastapi import APIRouter
from src.services import substance_service
from src.schemas.substance import Substance

router = APIRouter(tags=["substance"])

@router.get("/substances", response_model=list[Substance])
def get_all_substances(*, limit: int | None = None, offset: int = 0) -> list[Substance]:
    return substance_service.get_all_substances(limit=limit, offset=offset)


@router.get("/substances/{substance_id}", response_model=Substance)
def get_substance(substance_id: str) -> Substance:
    return substance_service.get_substance_by_id(substance_id=substance_id)


@router.get("/search", response_model=list[Substance])
def search_substances(q: str) -> list[Substance]:
    return substance_service.search_substances_by_name(q=q)
