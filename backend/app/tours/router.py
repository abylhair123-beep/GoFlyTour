from datetime import date

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.core.enums import TourCategory, TourType
from app.dependencies import get_db, require_admin
from app.tours.schemas import TourCreate, TourOut, TourUpdate
from app.tours.service import TourService

router = APIRouter(prefix='/tours', tags=['Tours'])


@router.get('', response_model=list[TourOut])
def list_tours(
    country: str | None = None,
    city: str | None = None,
    price_min: float | None = Query(default=None, ge=0),
    price_max: float | None = Query(default=None, ge=0),
    departure_from: date | None = None,
    departure_to: date | None = None,
    category: TourCategory | None = None,
    tour_type: TourType | None = None,
    search: str | None = None,
    sort: str = 'departure_asc',
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db),
) -> list[TourOut]:
    tours = TourService(db).list_tours(
        country=country,
        city=city,
        price_min=price_min,
        price_max=price_max,
        departure_from=departure_from,
        departure_to=departure_to,
        category=category,
        tour_type=tour_type,
        search=search,
        sort=sort,
        limit=limit,
        offset=offset,
    )
    return [TourOut.model_validate(t) for t in tours]


@router.get('/popular', response_model=list[TourOut])
def popular(db: Session = Depends(get_db)) -> list[TourOut]:
    return [TourOut.model_validate(t) for t in TourService(db).popular()]


@router.get('/{tour_id}', response_model=TourOut)
def get_tour(tour_id: int, db: Session = Depends(get_db)) -> TourOut:
    return TourOut.model_validate(TourService(db).get_tour(tour_id))


@router.post('', response_model=TourOut)
def create_tour(payload: TourCreate, _=Depends(require_admin), db: Session = Depends(get_db)) -> TourOut:
    return TourOut.model_validate(TourService(db).create(payload))


@router.patch('/{tour_id}', response_model=TourOut)
def update_tour(tour_id: int, payload: TourUpdate, _=Depends(require_admin), db: Session = Depends(get_db)) -> TourOut:
    return TourOut.model_validate(TourService(db).update(tour_id, payload))


@router.delete('/{tour_id}')
def delete_tour(tour_id: int, _=Depends(require_admin), db: Session = Depends(get_db)) -> dict:
    TourService(db).delete(tour_id)
    return {'message': 'Deleted'}
