from pydantic import BaseModel, EmailStr, Field

from app.users.schemas import UserOut


class LoginInput(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)


class TokenPair(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = 'bearer'
    user: UserOut


class RefreshInput(BaseModel):
    refresh_token: str
