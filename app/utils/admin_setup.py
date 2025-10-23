from sqlalchemy.orm import Session
from .password_util import bcrypt
from .. import models
from dotenv import load_dotenv
import os
from ..schemas import Role
from sqlalchemy.exc import IntegrityError

load_dotenv()

ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD")
ADMIN_EMAIL = os.getenv("ADMIN_EMAIL")

def create_admin_user(db: Session):
    try:
        admin_user = models.Users(
            username="admin",
            email=ADMIN_EMAIL,
            password=bcrypt(ADMIN_PASSWORD),
            role = Role.admin
        )
        db.add(admin_user)
        db.commit()
        db.refresh(admin_user)
        
        return admin_user
    except IntegrityError:
        print(f"Skipping admin user creation!")