import json
from datetime import date

from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.core.utils import slugify
from app.dependencies import RedisClient
from app.tours.models import Tour
from app.tours.repository import TourRepository
from app.tours.schemas import TourCreate, TourOut, TourUpdate


class TourService:
    def __init__(self, db: Session):
        self.repo = TourRepository(db)

    def list_tours(self, **kwargs) -> list[Tour]:
        cache_key = f"tours:list:{json.dumps(kwargs, default=str, sort_keys=True)}"
        redis_cli = RedisClient.get_client()
        if redis_cli:
            cached = redis_cli.get(cache_key)
            if cached:
                return [Tour(**item) for item in json.loads(cached)]
        tours = self.repo.list(**kwargs)
        if redis_cli:
            redis_cli.setex(cache_key, 120, json.dumps([TourOut.model_validate(t).model_dump(mode='json') for t in tours]))
        return tours

    def get_tour(self, tour_id: int) -> Tour:
        key = f'tour:detail:{tour_id}'
        redis_cli = RedisClient.get_client()
        if redis_cli:
            cached = redis_cli.get(key)
            if cached:
                return Tour(**json.loads(cached))
        tour = self.repo.get(tour_id)
        if not tour:
            raise HTTPException(status_code=404, detail='Tour not found')
        if redis_cli:
            redis_cli.setex(key, 300, TourOut.model_validate(tour).model_dump_json())
        return tour

    def create(self, payload: TourCreate) -> Tour:
        tour = Tour(**payload.model_dump(), slug=slugify(payload.title), rating_avg=0)
        return self.repo.save(tour)

    def update(self, tour_id: int, payload: TourUpdate) -> Tour:
        tour = self.get_tour(tour_id)
        data = payload.model_dump(exclude_none=True)
        for key, value in data.items():
            setattr(tour, key, value)
        if 'title' in data:
            tour.slug = slugify(str(data['title']))
        return self.repo.save(tour)

    def delete(self, tour_id: int) -> None:
        self.repo.delete(self.get_tour(tour_id))

    def popular(self) -> list[Tour]:
        key = 'tours:popular'
        redis_cli = RedisClient.get_client()
        if redis_cli:
            cached = redis_cli.get(key)
            if cached:
                return [Tour(**item) for item in json.loads(cached)]
        tours = self.repo.popular()
        if redis_cli:
            redis_cli.setex(key, 180, json.dumps([TourOut.model_validate(t).model_dump(mode='json') for t in tours]))
        return tours
