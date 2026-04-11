from collections.abc import Generator

import redis
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.enums import UserRole
from app.core.security import decode_token
from app.database import SessionLocal
from app.users.models import User

oauth2_scheme = OAuth2PasswordBearer(tokenUrl='/api/v1/auth/login')


class RedisClient:
    _client: redis.Redis | None = None

    @classmethod
    def get_client(cls) -> redis.Redis | None:
        if cls._client is None:
            try:
                cls._client = redis.Redis.from_url(settings.redis_url, decode_responses=True)
                cls._client.ping()
            except Exception:
                cls._client = None
        return cls._client


def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)) -> User:
    payload = decode_token(token)
    if payload.get('type') != 'access':
        raise HTTPException(status_code=401, detail='Invalid token type')
    user = db.get(User, int(payload.get('sub', 0)))
    if not user:
        raise HTTPException(status_code=401, detail='User not found')
    if not user.is_active:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail='User is blocked')
    return user


def require_admin(user: User = Depends(get_current_user)) -> User:
    if user.role != UserRole.admin:
        raise HTTPException(status_code=403, detail='Admin required')
    return user


def require_manager_or_admin(user: User = Depends(get_current_user)) -> User:
    if user.role not in {UserRole.manager, UserRole.admin}:
        raise HTTPException(status_code=403, detail='Manager or admin required')
    return user
