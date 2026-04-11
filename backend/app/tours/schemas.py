from datetime import date, datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field, model_validator

from app.core.enums import TourCategory, TourType


class TourBase(BaseModel):
    title: str = Field(min_length=3, max_length=255)
    short_description: str = Field(min_length=10, max_length=500)
    full_description: str = Field(min_length=20)
    country: str
    city: str
    category: TourCategory
    tour_type: TourType
    duration_days: int = Field(gt=0)
    price: Decimal = Field(ge=0)
    old_price: Decimal | None = Field(default=None, ge=0)
    currency: str = Field(default='USD', min_length=3, max_length=8)
    seats_total: int = Field(ge=0)
    seats_available: int = Field(ge=0)
    departure_date: date
    return_date: date
    hotel_name: str
    hotel_stars: int = Field(ge=1, le=5)
    meal_type: str
    transfer_included: bool = False
    visa_required: bool = False
    cover_image: str
    is_active: bool = True

    @model_validator(mode='after')
    def check_dates(self):
        if self.return_date < self.departure_date:
            raise ValueError('return_date must be after departure_date')
        if self.seats_available > self.seats_total:
            raise ValueError('seats_available cannot exceed seats_total')
        return self


class TourCreate(TourBase):
    pass


class TourUpdate(BaseModel):
    title: str | None = None
    short_description: str | None = None
    full_description: str | None = None
    country: str | None = None
    city: str | None = None
    category: TourCategory | None = None
    tour_type: TourType | None = None
    duration_days: int | None = Field(default=None, gt=0)
    price: Decimal | None = Field(default=None, ge=0)
    old_price: Decimal | None = Field(default=None, ge=0)
    seats_total: int | None = Field(default=None, ge=0)
    seats_available: int | None = Field(default=None, ge=0)
    departure_date: date | None = None
    return_date: date | None = None
    hotel_name: str | None = None
    hotel_stars: int | None = Field(default=None, ge=1, le=5)
    meal_type: str | None = None
    transfer_included: bool | None = None
    visa_required: bool | None = None
    cover_image: str | None = None
    is_active: bool | None = None


class TourOut(TourBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    slug: str
    rating_avg: Decimal
    created_at: datetime
    updated_at: datetime
