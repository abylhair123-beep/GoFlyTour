from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.reviews.models import Review


class ReviewRepository:
    def __init__(self, db: Session):
        self.db = db

    def get(self, review_id: int) -> Review | None:
        return self.db.get(Review, review_id)

    def list_by_tour(self, tour_id: int) -> list[Review]:
        return list(self.db.scalars(select(Review).where(Review.tour_id == tour_id).order_by(Review.created_at.desc())).all())

    def exists(self, user_id: int, tour_id: int) -> bool:
        return self.db.scalar(select(func.count(Review.id)).where(Review.user_id == user_id, Review.tour_id == tour_id)) > 0

    def save(self, review: Review) -> Review:
        self.db.add(review)
        self.db.commit()
        self.db.refresh(review)
        return review

    def delete(self, review: Review) -> None:
        self.db.delete(review)
        self.db.commit()
