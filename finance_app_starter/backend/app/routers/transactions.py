from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import select, func, desc
from .. import schemas, models
from ..deps import db_dep, user_dep
from ..utils.pagination import paginate

router = APIRouter()

@router.get("", response_model=schemas.PaginatedTransactions)
def list_transactions(
    page: int = 1, page_size: int = 20, 
    search: str | None = None,
    sort: str = "date_desc",
    month: int | None = None,
    year: int | None = None,
    category_id: int | None = None,
    db: Session = Depends(db_dep), user: models.User = Depends(user_dep),
):
    q = db.query(models.Transaction, models.Category.name.label("category_name")).outerjoin(models.Category, models.Transaction.category_id==models.Category.id).filter(models.Transaction.user_id==user.id)
    if search:
        like = f"%{search.lower()}%"
        q = q.filter(func.lower(models.Transaction.description).like(like))
    if month: q = q.filter(func.strftime("%m", models.Transaction.date)==f"{month:02d}")
    if year: q = q.filter(func.strftime("%Y", models.Transaction.date)==str(year))
    if category_id: q = q.filter(models.Transaction.category_id==category_id)
    # sorting
    if sort=="date_desc":
        q = q.order_by(desc(models.Transaction.date))
    elif sort=="date_asc":
        q = q.order_by(models.Transaction.date.asc())
    elif sort=="amount_desc":
        q = q.order_by(desc(models.Transaction.amount))
    else:
        q = q.order_by(models.Transaction.amount.asc())

    items_all, total = paginate(q, page, page_size)
    items = [schemas.TransactionOut(
        id=t.Transaction.id,
        date=t.Transaction.date,
        amount=float(t.Transaction.amount),
        description=t.Transaction.description,
        category_id=t.Transaction.category_id,
        category_name=t.category_name
    ) for t in items_all]
    return {"items": items, "total": total, "page": page, "page_size": page_size}

@router.post("", response_model=schemas.TransactionOut)
def add_transaction(payload: schemas.TransactionIn, db: Session = Depends(db_dep), user: models.User = Depends(user_dep)):
    if payload.category_id:
        cat = db.get(models.Category, payload.category_id)
        if not cat or cat.user_id != user.id:
            raise HTTPException(status_code=400, detail="Bad category")
    t = models.Transaction(user_id=user.id, date=payload.date, amount=payload.amount, description=payload.description, category_id=payload.category_id)
    db.add(t); db.commit(); db.refresh(t)
    cname = db.query(models.Category.name).filter(models.Category.id==t.category_id).scalar()
    return schemas.TransactionOut(id=t.id, date=t.date, amount=float(t.amount), description=t.description, category_id=t.category_id, category_name=cname)
