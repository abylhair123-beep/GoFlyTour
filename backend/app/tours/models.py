from datetime import date, datetime
from decimal import Decimal

from sqlalchemy import Boolean, Date, DateTime, Enum, Numeric, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.enums import TourCategory, TourType
from app.database import Base


class Tour(Base):
    __tablename__ = 'tours'

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String(255), index=True)
    slug: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    short_description: Mapped[str] = mapped_column(String(500))
    full_description: Mapped[str] = mapped_column(Text)
    country: Mapped[str] = mapped_column(String(120), index=True)
    city: Mapped[str] = mapped_column(String(120), index=True)
    category: Mapped[TourCategory] = mapped_column(Enum(TourCategory), index=True)
    tour_type: Mapped[TourType] = mapped_column(Enum(TourType), index=True)
    duration_days: Mapped[int]
    price: Mapped[Decimal] = mapped_column(Numeric(10, 2), index=True)
    old_price: Mapped[Decimal | None] = mapped_column(Numeric(10, 2), nullable=True)
    currency: Mapped[str] = mapped_column(String(8), default='USD')
    seats_total: Mapped[int]
    seats_available: Mapped[int] = mapped_column(index=True)
    departure_date: Mapped[date] = mapped_column(Date, index=True)
    return_date: Mapped[date] = mapped_column(Date, index=True)
    hotel_name: Mapped[str] = mapped_column(String(255))
    hotel_stars: Mapped[int]
    meal_type: Mapped[str] = mapped_column(String(50))
    transfer_included: Mapped[bool] = mapped_column(Boolean, default=False)
    visa_required: Mapped[bool] = mapped_column(Boolean, default=False)
    rating_avg: Mapped[Decimal] = mapped_column(Numeric(3, 2), default=0)
    cover_image: Mapped[str] = mapped_column(String(500))
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, index=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=datetime.utcnow, onupdate=datetime.utcnow
    )

    bookings = relationship('Booking', back_populates='tour', cascade='all,delete-orphan')
    reviews = relationship('Review', back_populates='tour', cascade='all,delete-orphan')
    favorites = relationship('Favorite', back_populates='tour', cascade='all,delete-orphan')
