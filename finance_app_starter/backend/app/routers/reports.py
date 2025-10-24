from fastapi import APIRouter, Depends, Response
from sqlalchemy.orm import Session
from sqlalchemy import func, case
from .. import schemas, models
from ..deps import db_dep, user_dep
from ..utils.exporters import to_csv, to_pdf

router = APIRouter()

@router.get("/summary", response_model=schemas.SummaryOut)
def summary(period: str = "monthly", year: int | None = None, month: int | None = None, db: Session = Depends(db_dep), user: models.User = Depends(user_dep)):
    tx = db.query(models.Transaction).filter(models.Transaction.user_id==user.id)
    if year: tx = tx.filter(func.strftime("%Y", models.Transaction.date)==str(year))
    if month: tx = tx.filter(func.strftime("%m", models.Transaction.date)==f"{month:02d}")
    # join category to know type
    txj = tx.join(models.Category, models.Transaction.category_id==models.Category.id, isouter=True)

    income_total = txj.with_entities(func.sum(case((models.Category.type=="income", models.Transaction.amount), else_=0))).scalar() or 0
    expense_total = txj.with_entities(func.sum(case((models.Category.type=="expense", models.Transaction.amount), else_=0))).scalar() or 0
    net = float(income_total) - float(expense_total)

    by_cat = txj.with_entities(func.coalesce(models.Category.name, "Uncategorized").label("category"),
                               func.sum(models.Transaction.amount).label("total")).group_by("category").order_by(func.sum(models.Transaction.amount).desc()).all()
    by_category = [{"category": c, "total": float(t)} for c, t in by_cat]

    if period=="monthly":
        fmt = "%Y-%m"
        label = func.strftime(fmt, models.Transaction.date)
    else:
        fmt = "%Y"
        label = func.strftime(fmt, models.Transaction.date)
    trend_rows = txj.with_entities(label.label("period"),
                          func.sum(case((models.Category.type=="income", models.Transaction.amount), else_=0)).label("income"),
                          func.sum(case((models.Category.type=="expense", models.Transaction.amount), else_=0)).label("expense"),
                         ).group_by("period").order_by("period").all()
    trend = [{"period": p, "income": float(i or 0), "expense": float(e or 0)} for p, i, e in trend_rows]

    return {"total_income": float(income_total), "total_expense": float(expense_total), "net": net, "by_category": by_category, "trend": trend}

@router.get("/export.csv")
def export_csv(year: int | None = None, month: int | None = None, db: Session = Depends(db_dep), user: models.User = Depends(user_dep)):
    q = db.query(models.Transaction.date, models.Transaction.amount, models.Transaction.description, models.Category.name.label("category")).outerjoin(models.Category, models.Transaction.category_id==models.Category.id).filter(models.Transaction.user_id==user.id)
    if year: q = q.filter(func.strftime("%Y", models.Transaction.date)==str(year))
    if month: q = q.filter(func.strftime("%m", models.Transaction.date)==f"{month:02d}")
    rows = [{"date": str(d), "amount": float(a), "description": desc, "category": cat} for d, a, desc, cat in q.order_by(models.Transaction.date).all()]
    csv_bytes = to_csv(rows)
    return Response(content=csv_bytes, media_type="text/csv", headers={"Content-Disposition":"attachment; filename=report.csv"})

@router.get("/export.pdf")
def export_pdf(year: int | None = None, month: int | None = None, db: Session = Depends(db_dep), user: models.User = Depends(user_dep)):
    summ = summary("monthly", year, month, db, user)
    pdf_bytes = to_pdf({"total_income": summ["total_income"], "total_expense": summ["total_expense"], "net": summ["net"]}, summ["by_category"], summ["trend"])
    return Response(content=pdf_bytes, media_type="application/pdf", headers={"Content-Disposition":"attachment; filename=report.pdf"})
