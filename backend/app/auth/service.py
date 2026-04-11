from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.auth.schemas import LoginInput, TokenPair
from app.core.security import create_access_token, create_refresh_token, decode_token, verify_password
from app.users.models import User
from app.users.repository import UserRepository
from app.users.schemas import UserOut


class AuthService:
    def __init__(self, db: Session):
        self.db = db
        self.repo = UserRepository(db)

    def login(self, payload: LoginInput) -> TokenPair:
        user = self.repo.get_by_email(payload.email)
        if not user or not verify_password(payload.password, user.hashed_password):
            raise HTTPException(status_code=401, detail='Invalid credentials')
        if not user.is_active:
            raise HTTPException(status_code=403, detail='User is blocked')
        return self._build_tokens(user)

    def refresh(self, refresh_token: str) -> TokenPair:
        payload = decode_token(refresh_token)
        if payload.get('type') != 'refresh':
            raise HTTPException(status_code=401, detail='Invalid token type')
        subject = payload.get('sub')
        if not subject:
            raise HTTPException(status_code=401, detail='Invalid token subject')
        user = self.db.get(User, int(subject))
        if not user or not user.is_active:
            raise HTTPException(status_code=401, detail='User invalid')
        return self._build_tokens(user)

    @staticmethod
    def _build_tokens(user: User) -> TokenPair:
        return TokenPair(
            access_token=create_access_token(str(user.id)),
            refresh_token=create_refresh_token(str(user.id)),
            user=UserOut.model_validate(user),
        )
