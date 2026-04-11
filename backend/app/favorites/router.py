from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.dependencies import get_current_user, get_db
from app.favorites.schemas import FavoriteOut
from app.favorites.service import FavoriteService
from app.users.models import User

router = APIRouter(prefix='/favorites', tags=['Favorites'])


@router.post('/{tour_id}', response_model=FavoriteOut)
def add_favorite(tour_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> FavoriteOut:
    return FavoriteOut.model_validate(FavoriteService(db).add(user, tour_id))


@router.delete('/{tour_id}')
def remove_favorite(tour_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> dict:
    FavoriteService(db).remove(user, tour_id)
    return {'message': 'Removed'}


@router.get('', response_model=list[FavoriteOut])
def list_favorites(user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> list[FavoriteOut]:
    favorites = FavoriteService(db).repo.list_user(user.id)
    return [FavoriteOut.model_validate(x) for x in favorites]
