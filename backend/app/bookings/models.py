from datetime import datetime
from decimal import Decimal

from sqlalchemy import DateTime, Enum, ForeignKey, Numeric, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.enums import BookingStatus, PaymentStatus
from app.database import Base


class Booking(Base):
    __tablename__ = 'bookings'
    __table_args__ = (UniqueConstraint('user_id', 'tour_id', 'created_at', name='uq_booking_time'),)

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id', ondelete='CASCADE'), index=True)
    tour_id: Mapped[int] = mapped_column(ForeignKey('tours.id', ondelete='CASCADE'), index=True)
    persons_count: Mapped[int]
    total_price: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    status: Mapped[BookingStatus] = mapped_column(Enum(BookingStatus), default=BookingStatus.pending, index=True)
    payment_status: Mapped[PaymentStatus] = mapped_column(Enum(PaymentStatus), default=PaymentStatus.unpaid, index=True)
    manager_comment: Mapped[str | None] = mapped_column(String(500), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=datetime.utcnow, onupdate=datetime.utcnow
    )

    user = relationship('User', back_populates='bookings')
    tour = relationship('Tour', back_populates='bookings')
    payment = relationship('Payment', back_populates='booking', uselist=False, cascade='all,delete-orphan')
