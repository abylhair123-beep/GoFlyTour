from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from app.bookings.models import Booking
from app.core.enums import BookingStatus


class BookingRepository:
    def __init__(self, db: Session):
        self.db = db

    def save(self, booking: Booking) -> Booking:
        self.db.add(booking)
        self.db.commit()
        self.db.refresh(booking)
        return booking

    def get(self, booking_id: int) -> Booking | None:
        return self.db.scalar(select(Booking).where(Booking.id == booking_id).options(joinedload(Booking.tour), joinedload(Booking.user)))

    def list_by_user(self, user_id: int) -> list[Booking]:
        return list(self.db.scalars(select(Booking).where(Booking.user_id == user_id).order_by(Booking.created_at.desc())).all())

    def list_all(self) -> list[Booking]:
        return list(self.db.scalars(select(Booking).order_by(Booking.created_at.desc())).all())

    def pending(self) -> list[Booking]:
        return list(self.db.scalars(select(Booking).where(Booking.status == BookingStatus.pending).order_by(Booking.created_at.desc())).all())
