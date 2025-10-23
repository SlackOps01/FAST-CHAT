from fastapi import HTTPException, Depends, status, APIRouter
from .. import models, schemas
from ..database import get_db
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from ..utils.password_util import bcrypt
from ..oauth2 import get_current_user
from ..schemas import TokenData, Role

router = APIRouter(
    prefix="/users",
    tags=['users']
)

@router.post("/", status_code=201, response_model=schemas.UserResponse)
def create_user(blob: schemas.User, db: Session = Depends(get_db)):
    try:
        blob.password = bcrypt(blob.password)
        new_user = models.Users(**blob.model_dump())
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return new_user
    
    except IntegrityError:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="User with username or email already exists!",
        )
    

@router.get("/", response_model=list[schemas.UserResponse])
def get_users(db: Session = Depends(get_db), current_user: TokenData = Depends(get_current_user)):
    if current_user.role != Role.admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not allowed!"
        )
    users = db.query(models.Users).all()
    return users