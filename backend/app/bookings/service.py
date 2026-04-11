from decimal import Decimal

from fastapi import BackgroundTasks, HTTPException
from sqlalchemy.orm import Session

from app.bookings.models import Booking
from app.bookings.repository import BookingRepository
from app.bookings.schemas import BookingCreate, BookingStatusUpdate
from app.core.enums import BookingStatus, PaymentStatus, UserRole
from app.core.utils import logger
from app.tours.models import Tour
from app.users.models import User


class BookingService:
    def __init__(self, db: Session):
        self.db = db
        self.repo = BookingRepository(db)

    def create(self, user: User, payload: BookingCreate, bg: BackgroundTasks) -> Booking:
        tour = self.db.get(Tour, payload.tour_id)
        if not tour or not tour.is_active:
            raise HTTPException(status_code=404, detail='Tour not found')
        if tour.seats_available < payload.persons_count:
            raise HTTPException(status_code=400, detail='Not enough seats')
        tour.seats_available -= payload.persons_count
        total = Decimal(tour.price) * payload.persons_count
        booking = Booking(
            user_id=user.id,
            tour_id=tour.id,
            persons_count=payload.persons_count,
            total_price=total,
            status=BookingStatus.pending,
            payment_status=PaymentStatus.unpaid,
        )
        self.db.add(tour)
        saved = self.repo.save(booking)
        bg.add_task(self._send_confirmation_log, user.email, saved.id)
        return saved

    @staticmethod
    def _send_confirmation_log(email: str, booking_id: int) -> None:
        logger.info('Confirmation sent to %s for booking %s', email, booking_id)

    def cancel_by_user(self, user: User, booking_id: int) -> Booking:
        booking = self.repo.get(booking_id)
        if not booking or booking.user_id != user.id:
            raise HTTPException(status_code=404, detail='Booking not found')
        if booking.status == BookingStatus.cancelled:
            return booking
        booking.status = BookingStatus.cancelled
        booking.tour.seats_available += booking.persons_count
        return self.repo.save(booking)

    def change_status(self, actor: User, booking_id: int, payload: BookingStatusUpdate) -> Booking:
        if actor.role not in {UserRole.manager, UserRole.admin}:
            raise HTTPException(status_code=403, detail='Forbidden')
        booking = self.repo.get(booking_id)
        if not booking:
            raise HTTPException(status_code=404, detail='Booking not found')
        if booking.status != BookingStatus.cancelled and payload.status == BookingStatus.cancelled:
            booking.tour.seats_available += booking.persons_count
        booking.status = payload.status
        booking.manager_comment = payload.manager_comment
        return self.repo.save(booking)
