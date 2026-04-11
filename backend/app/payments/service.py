import uuid

from fastapi import BackgroundTasks, HTTPException
from sqlalchemy.orm import Session

from app.bookings.models import Booking
from app.core.enums import BookingStatus, PaymentRecordStatus, PaymentStatus
from app.core.utils import logger
from app.payments.models import Payment
from app.payments.repository import PaymentRepository


class PaymentService:
    def __init__(self, db: Session):
        self.db = db
        self.repo = PaymentRepository(db)

    def create(self, booking_id: int) -> Payment:
        booking = self.db.get(Booking, booking_id)
        if not booking:
            raise HTTPException(status_code=404, detail='Booking not found')
        if booking.payment_status == PaymentStatus.paid:
            raise HTTPException(status_code=400, detail='Already paid')
        if booking.payment:
            return booking.payment
        payment = Payment(booking_id=booking.id, amount=booking.total_price, transaction_ref=f'TRX-{uuid.uuid4().hex[:12]}')
        return self.repo.save(payment)

    def mark_success(self, payment_id: int, bg: BackgroundTasks) -> Payment:
        payment = self.repo.get(payment_id)
        if not payment:
            raise HTTPException(status_code=404, detail='Payment not found')
        payment.status = PaymentRecordStatus.success
        payment.booking.payment_status = PaymentStatus.paid
        payment.booking.status = BookingStatus.confirmed
        saved = self.repo.save(payment)
        bg.add_task(self._log_payment, payment.id, True)
        return saved

    def mark_fail(self, payment_id: int, bg: BackgroundTasks) -> Payment:
        payment = self.repo.get(payment_id)
        if not payment:
            raise HTTPException(status_code=404, detail='Payment not found')
        payment.status = PaymentRecordStatus.failed
        payment.booking.payment_status = PaymentStatus.unpaid
        saved = self.repo.save(payment)
        bg.add_task(self._log_payment, payment.id, False)
        return saved

    @staticmethod
    def _log_payment(payment_id: int, ok: bool) -> None:
        logger.info('Payment %s status updated: %s', payment_id, ok)
