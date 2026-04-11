from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.core.security import hash_password, verify_password
from app.users.models import User
from app.users.repository import UserRepository
from app.users.schemas import ChangePassword, UserCreate, UserUpdate


class UserService:
    def __init__(self, db: Session):
        self.repo = UserRepository(db)

    def create_user(self, payload: UserCreate) -> User:
        if self.repo.get_by_email(payload.email):
            raise HTTPException(status_code=400, detail='Email already registered')
        if self.repo.get_by_phone(payload.phone):
            raise HTTPException(status_code=400, detail='Phone already registered')
        user = User(
            first_name=payload.first_name,
            last_name=payload.last_name,
            email=payload.email,
            phone=payload.phone,
            hashed_password=hash_password(payload.password),
        )
        return self.repo.save(user)

    def update_profile(self, user: User, payload: UserUpdate) -> User:
        if payload.phone and payload.phone != user.phone and self.repo.get_by_phone(payload.phone):
            raise HTTPException(status_code=400, detail='Phone already registered')
        for field in ['first_name', 'last_name', 'phone']:
            value = getattr(payload, field)
            if value is not None:
                setattr(user, field, value)
        return self.repo.save(user)

    def change_password(self, user: User, payload: ChangePassword) -> None:
        if not verify_password(payload.old_password, user.hashed_password):
            raise HTTPException(status_code=400, detail='Invalid old password')
        user.hashed_password = hash_password(payload.new_password)
        self.repo.save(user)
