from datetime import date

from sqlalchemy import and_, asc, desc, select
from sqlalchemy.orm import Session

from app.core.enums import TourCategory, TourType
from app.tours.models import Tour


class TourRepository:
    def __init__(self, db: Session):
        self.db = db

    def list(
        self,
        *,
        country: str | None,
        city: str | None,
        price_min: float | None,
        price_max: float | None,
        departure_from: date | None,
        departure_to: date | None,
        category: TourCategory | None,
        tour_type: TourType | None,
        search: str | None,
        sort: str,
        limit: int,
        offset: int,
    ) -> list[Tour]:
        q = select(Tour).where(Tour.is_active.is_(True))
        filters = []
        if country:
            filters.append(Tour.country == country)
        if city:
            filters.append(Tour.city == city)
        if price_min is not None:
            filters.append(Tour.price >= price_min)
        if price_max is not None:
            filters.append(Tour.price <= price_max)
        if departure_from:
            filters.append(Tour.departure_date >= departure_from)
        if departure_to:
            filters.append(Tour.departure_date <= departure_to)
        if category:
            filters.append(Tour.category == category)
        if tour_type:
            filters.append(Tour.tour_type == tour_type)
        if search:
            filters.append(Tour.title.ilike(f'%{search}%'))
        if filters:
            q = q.where(and_(*filters))

        order_map = {
            'price_asc': asc(Tour.price),
            'price_desc': desc(Tour.price),
            'rating_desc': desc(Tour.rating_avg),
            'departure_asc': asc(Tour.departure_date),
            'departure_desc': desc(Tour.departure_date),
        }
        q = q.order_by(order_map.get(sort, asc(Tour.departure_date))).limit(limit).offset(offset)
        return list(self.db.scalars(q).all())

    def get(self, tour_id: int) -> Tour | None:
        return self.db.get(Tour, tour_id)

    def popular(self, limit: int = 6) -> list[Tour]:
        q = select(Tour).where(Tour.is_active.is_(True)).order_by(desc(Tour.rating_avg)).limit(limit)
        return list(self.db.scalars(q).all())

    def save(self, tour: Tour) -> Tour:
        self.db.add(tour)
        self.db.commit()
        self.db.refresh(tour)
        return tour

    def delete(self, tour: Tour) -> None:
        self.db.delete(tour)
        self.db.commit()
