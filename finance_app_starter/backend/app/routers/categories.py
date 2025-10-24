from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import schemas, models
from ..deps import db_dep, user_dep

router = APIRouter()

@router.get("", response_model=list[schemas.CategoryOut])
def list_categories(db: Session = Depends(db_dep), user: models.User = Depends(user_dep)):
    return db.query(models.Category).filter_by(user_id=user.id).order_by(models.Category.name).all()

@router.post("", response_model=schemas.CategoryOut)
def add_category(payload: schemas.CategoryIn, db: Session = Depends(db_dep), user: models.User = Depends(user_dep)):
    existing = db.query(models.Category).filter_by(user_id=user.id, name=payload.name).first()
    if existing:
        raise HTTPException(status_code=400, detail="Category exists")
    c = models.Category(user_id=user.id, name=payload.name, type=payload.type)
    db.add(c); db.commit(); db.refresh(c)
    return c
