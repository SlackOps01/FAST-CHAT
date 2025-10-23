from .database import Base
from sqlalchemy import Column, DateTime, String, Enum as SQLEnum
from .schemas import Role
from uuid import uuid4
from sqlalchemy.sql import func

class Users(Base):
    __tablename__ = "users"
    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid4()))
    username = Column(String, index=True, unique=True, nullable=False)
    email = Column(String, index=True, unique=True, nullable=False)
    password = Column(String, nullable=False)
    role = Column(SQLEnum(Role), default=Role.user)
    date_created = Column(DateTime(timezone=True), server_default=func.now())
    date_updated = Column(DateTime(timezone=True), server_onupdate=func.now())


