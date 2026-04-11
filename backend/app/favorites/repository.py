from sqlalchemy import select
from sqlalchemy.orm import Session

from app.favorites.models import Favorite


class FavoriteRepository:
    def __init__(self, db: Session):
        self.db = db

    def get(self, user_id: int, tour_id: int) -> Favorite | None:
        return self.db.scalar(select(Favorite).where(Favorite.user_id == user_id, Favorite.tour_id == tour_id))

    def list_user(self, user_id: int) -> list[Favorite]:
        return list(self.db.scalars(select(Favorite).where(Favorite.user_id == user_id).order_by(Favorite.created_at.desc())).all())

    def save(self, favorite: Favorite) -> Favorite:
        self.db.add(favorite)
        self.db.commit()
        self.db.refresh(favorite)
        return favorite

    def delete(self, favorite: Favorite) -> None:
        self.db.delete(favorite)
        self.db.commit()
