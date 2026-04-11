from decimal import Decimal

from fastapi import HTTPException
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.bookings.models import Booking
from app.core.enums import BookingStatus, UserRole
from app.reviews.models import Review
from app.reviews.repository import ReviewRepository
from app.reviews.schemas import ReviewCreate, ReviewUpdate
from app.tours.models import Tour
from app.users.models import User


class ReviewService:
    def __init__(self, db: Session):
        self.db = db
        self.repo = ReviewRepository(db)

    def create(self, user: User, payload: ReviewCreate) -> Review:
        booked = self.db.scalar(
            select(func.count(Booking.id)).where(
                Booking.user_id == user.id,
                Booking.tour_id == payload.tour_id,
                Booking.status.in_([BookingStatus.confirmed, BookingStatus.completed, BookingStatus.pending]),
            )
        )
        if not booked:
            raise HTTPException(status_code=400, detail='Booking required for review')
        if self.repo.exists(user.id, payload.tour_id):
            raise HTTPException(status_code=400, detail='Review already exists')
        review = Review(user_id=user.id, tour_id=payload.tour_id, rating=payload.rating, text=payload.text)
        saved = self.repo.save(review)
        self._recalc_tour_rating(payload.tour_id)
        return saved

    def update(self, user: User, review_id: int, payload: ReviewUpdate) -> Review:
        review = self.repo.get(review_id)
        if not review:
            raise HTTPException(status_code=404, detail='Review not found')
        if review.user_id != user.id:
            raise HTTPException(status_code=403, detail='Forbidden')
        for k, v in payload.model_dump(exclude_none=True).items():
            setattr(review, k, v)
        saved = self.repo.save(review)
        self._recalc_tour_rating(review.tour_id)
        return saved

    def delete(self, user: User, review_id: int) -> None:
        review = self.repo.get(review_id)
        if not review:
            raise HTTPException(status_code=404, detail='Review not found')
        if user.role != UserRole.admin and review.user_id != user.id:
            raise HTTPException(status_code=403, detail='Forbidden')
        tour_id = review.tour_id
        self.repo.delete(review)
        self._recalc_tour_rating(tour_id)

    def _recalc_tour_rating(self, tour_id: int) -> None:
        avg = self.db.scalar(select(func.avg(Review.rating)).where(Review.tour_id == tour_id)) or 0
        tour = self.db.get(Tour, tour_id)
        if tour:
            tour.rating_avg = Decimal(str(round(float(avg), 2)))
            self.db.add(tour)
            self.db.commit()
