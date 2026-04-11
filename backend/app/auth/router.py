from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.auth.schemas import LoginInput, RefreshInput, TokenPair
from app.auth.service import AuthService
from app.dependencies import get_current_user, get_db
from app.users.schemas import ChangePassword, UserCreate, UserOut, UserUpdate
from app.users.service import UserService

router = APIRouter(prefix='/auth', tags=['Auth'])


@router.post('/register', response_model=UserOut)
def register(payload: UserCreate, db: Session = Depends(get_db)) -> UserOut:
    user = UserService(db).create_user(payload)
    return UserOut.model_validate(user)


@router.post('/login', response_model=TokenPair)
def login(payload: LoginInput, db: Session = Depends(get_db)) -> TokenPair:
    return AuthService(db).login(payload)


@router.post('/refresh', response_model=TokenPair)
def refresh(payload: RefreshInput, db: Session = Depends(get_db)) -> TokenPair:
    return AuthService(db).refresh(payload.refresh_token)


@router.get('/me', response_model=UserOut)
def me(user=Depends(get_current_user)) -> UserOut:
    return UserOut.model_validate(user)


@router.patch('/me', response_model=UserOut)
def update_me(payload: UserUpdate, user=Depends(get_current_user), db: Session = Depends(get_db)) -> UserOut:
    return UserOut.model_validate(UserService(db).update_profile(user, payload))


@router.post('/change-password')
def change_password(payload: ChangePassword, user=Depends(get_current_user), db: Session = Depends(get_db)) -> dict:
    UserService(db).change_password(user, payload)
    return {'message': 'Password updated'}
