from fastapi import APIRouter, BackgroundTasks, Depends
from sqlalchemy.orm import Session

from app.bookings.schemas import BookingCreate, BookingOut, BookingStatusUpdate
from app.bookings.service import BookingService
from app.dependencies import get_current_user, get_db, require_manager_or_admin
from app.users.models import User

router = APIRouter(prefix='/bookings', tags=['Bookings'])
manager_router = APIRouter(prefix='/manager', tags=['Manager'])


@router.post('', response_model=BookingOut)
def create_booking(
    payload: BookingCreate,
    bg: BackgroundTasks,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> BookingOut:
    return BookingOut.model_validate(BookingService(db).create(user, payload, bg))


@router.get('/my', response_model=list[BookingOut])
def my_bookings(user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> list[BookingOut]:
    bookings = BookingService(db).repo.list_by_user(user.id)
    return [BookingOut.model_validate(b) for b in bookings]


@router.patch('/{booking_id}/cancel', response_model=BookingOut)
def cancel_booking(booking_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> BookingOut:
    return BookingOut.model_validate(BookingService(db).cancel_by_user(user, booking_id))


@router.get('', response_model=list[BookingOut])
def all_bookings(_: User = Depends(require_manager_or_admin), db: Session = Depends(get_db)) -> list[BookingOut]:
    bookings = BookingService(db).repo.list_all()
    return [BookingOut.model_validate(b) for b in bookings]


@router.patch('/{booking_id}/status', response_model=BookingOut)
def update_status(
    booking_id: int,
    payload: BookingStatusUpdate,
    actor: User = Depends(require_manager_or_admin),
    db: Session = Depends(get_db),
) -> BookingOut:
    return BookingOut.model_validate(BookingService(db).change_status(actor, booking_id, payload))


@manager_router.get('/bookings/pending', response_model=list[BookingOut])
def pending_bookings(_: User = Depends(require_manager_or_admin), db: Session = Depends(get_db)) -> list[BookingOut]:
    bookings = BookingService(db).repo.pending()
    return [BookingOut.model_validate(b) for b in bookings]
