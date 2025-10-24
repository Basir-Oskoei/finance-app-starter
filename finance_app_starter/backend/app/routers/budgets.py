from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
from .. import schemas, models
from ..deps import db_dep, user_dep

router = APIRouter()

@router.get("", response_model=list[schemas.BudgetOut])
def list_budgets(db: Session = Depends(db_dep), user: models.User = Depends(user_dep)):
    return db.query(models.Budget).filter_by(user_id=user.id).all()

@router.post("", response_model=schemas.BudgetOut)
def upsert_budget(payload: schemas.BudgetIn, db: Session = Depends(db_dep), user: models.User = Depends(user_dep)):
    q = db.query(models.Budget).filter_by(user_id=user.id, category_id=payload.category_id, month=payload.month, year=payload.year)
    b = q.first()
    if b:
        b.amount = payload.amount
    else:
        b = models.Budget(user_id=user.id, category_id=payload.category_id, month=payload.month, year=payload.year, amount=payload.amount)
        db.add(b)
    db.commit(); db.refresh(b)
    return b
