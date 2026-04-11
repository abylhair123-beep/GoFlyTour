from fastapi import APIRouter, Depends
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.bookings.models import Booking
from app.dependencies import get_db, require_admin
from app.reviews.models import Review
from app.tours.models import Tour
from app.users.models import User
from app.users.schemas import ToggleActiveOut, UserOut

router = APIRouter(prefix='/admin', tags=['Admin'])


@router.get('/users', response_model=list[UserOut])
def list_users(_: User = Depends(require_admin), db: Session = Depends(get_db)) -> list[UserOut]:
    users = list(db.scalars(select(User).order_by(User.created_at.desc())).all())
    return [UserOut.model_validate(u) for u in users]


@router.patch('/users/{user_id}/toggle-active', response_model=ToggleActiveOut)
def toggle_user(user_id: int, _: User = Depends(require_admin), db: Session = Depends(get_db)) -> ToggleActiveOut:
    user = db.get(User, user_id)
    if not user:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail='User not found')
    user.is_active = not user.is_active
    db.add(user)
    db.commit()
    return ToggleActiveOut(user_id=user.id, is_active=user.is_active)


@router.get('/stats')
def stats(_: User = Depends(require_admin), db: Session = Depends(get_db)) -> dict:
    return {
        'users': db.scalar(select(func.count(User.id))) or 0,
        'tours': db.scalar(select(func.count(Tour.id))) or 0,
        'bookings': db.scalar(select(func.count(Booking.id))) or 0,
        'reviews': db.scalar(select(func.count(Review.id))) or 0,
    }
