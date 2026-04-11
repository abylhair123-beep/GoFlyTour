from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field

from app.core.enums import BookingStatus, PaymentStatus


class BookingCreate(BaseModel):
    tour_id: int
    persons_count: int = Field(gt=0)


class BookingStatusUpdate(BaseModel):
    status: BookingStatus
    manager_comment: str | None = Field(default=None, max_length=500)


class BookingOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    tour_id: int
    persons_count: int
    total_price: Decimal
    status: BookingStatus
    payment_status: PaymentStatus
    manager_comment: str | None
    created_at: datetime
    updated_at: datetime
