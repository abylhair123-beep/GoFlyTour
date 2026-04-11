from fastapi import APIRouter, BackgroundTasks, Depends
from sqlalchemy.orm import Session

from app.dependencies import get_db, require_manager_or_admin
from app.payments.schemas import PaymentOut
from app.payments.service import PaymentService

router = APIRouter(prefix='/payments', tags=['Payments'])


@router.post('/{booking_id}', response_model=PaymentOut)
def create_payment(booking_id: int, _=Depends(require_manager_or_admin), db: Session = Depends(get_db)) -> PaymentOut:
    return PaymentOut.model_validate(PaymentService(db).create(booking_id))


@router.patch('/{payment_id}/success', response_model=PaymentOut)
def success(
    payment_id: int,
    bg: BackgroundTasks,
    _=Depends(require_manager_or_admin),
    db: Session = Depends(get_db),
) -> PaymentOut:
    return PaymentOut.model_validate(PaymentService(db).mark_success(payment_id, bg))


@router.patch('/{payment_id}/fail', response_model=PaymentOut)
def fail(
    payment_id: int,
    bg: BackgroundTasks,
    _=Depends(require_manager_or_admin),
    db: Session = Depends(get_db),
) -> PaymentOut:
    return PaymentOut.model_validate(PaymentService(db).mark_fail(payment_id, bg))
