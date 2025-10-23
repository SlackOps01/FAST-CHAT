from pydantic import BaseModel, EmailStr
from enum import Enum
from datetime import datetime


class Role(str, Enum):
    admin = "admin"
    user = "user"

class TokenData(BaseModel):
    id: str
    username: str
    role: Role

class User(BaseModel):
    username: str
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: str
    username: str
    email: EmailStr
    role: Role
    date_created: datetime
    date_updated: datetime | None = None

