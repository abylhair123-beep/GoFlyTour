from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.favorites.models import Favorite
from app.favorites.repository import FavoriteRepository
from app.tours.models import Tour
from app.users.models import User


class FavoriteService:
    def __init__(self, db: Session):
        self.db = db
        self.repo = FavoriteRepository(db)

    def add(self, user: User, tour_id: int) -> Favorite:
        if not self.db.get(Tour, tour_id):
            raise HTTPException(status_code=404, detail='Tour not found')
        existing = self.repo.get(user.id, tour_id)
        if existing:
            raise HTTPException(status_code=400, detail='Already in favorites')
        return self.repo.save(Favorite(user_id=user.id, tour_id=tour_id))

    def remove(self, user: User, tour_id: int) -> None:
        existing = self.repo.get(user.id, tour_id)
        if not existing:
            return
        self.repo.delete(existing)
