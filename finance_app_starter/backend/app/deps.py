from fastapi import Depends
from sqlalchemy.orm import Session
from .database import get_db
from .auth import get_current_user
from .models import User

def db_dep(db: Session = Depends(get_db)):
    return db

def user_dep(user: User = Depends(get_current_user)):
    return user
