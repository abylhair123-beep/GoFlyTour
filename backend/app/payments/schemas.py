from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict

from app.core.enums import PaymentProvider, PaymentRecordStatus


class PaymentOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    booking_id: int
    amount: Decimal
    provider: PaymentProvider
    status: PaymentRecordStatus
    transaction_ref: str
    created_at: datetime
    updated_at: datetime
