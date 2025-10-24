# tools/import_csv.py
import sys, csv
from datetime import datetime
from pathlib import Path
from app.database import SessionLocal
from app import models

def parse_date(s: str) -> str:
    s = s.strip()
    # accept both 2025-10-01 and 01/10/2025
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y", "%Y/%m/%d"):
        try:
            return datetime.strptime(s, fmt).date().isoformat()
        except ValueError:
            pass
    raise ValueError(f"Unrecognised date format: {s}")

def main(path: str):
    p = Path(path)
    if not p.exists():
        raise SystemExit(f"CSV not found: {p}")

    db = SessionLocal()
    created_cats = 0
    created_tx = 0

    with p.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        required = {"date","description","amount","category","type"}
        if not required.issubset(set([c.lower() for c in reader.fieldnames or []])):
            raise SystemExit("CSV must have columns: date,description,amount,category,type")

        for row in reader:
            date = parse_date(row["date"])
            desc = (row["description"] or "").strip()
            amount = float(row["amount"])
            cat_name = (row["category"] or "Uncategorized").strip()
            cat_type = (row["type"] or "expense").strip().lower()

            # upsert category (per user=demo for quick import; adjust if you use your own user)
            user = db.query(models.User).filter(models.User.email=="demo@example.com").first()
            if not user:
                # fallback: make the demo user
                user = models.User(email="demo@example.com", password_hash="$2b$12$5r2wL0J6Ttb0x1z0X3U2ruQK5lPqAGJXk7W0b7/Wv2lGx2Vv3gSCS")  # 'password'
                db.add(user); db.commit(); db.refresh(user)

            cat = db.query(models.Category).filter_by(user_id=user.id, name=cat_name).first()
            if not cat:
                cat = models.Category(user_id=user.id, name=cat_name, type=cat_type if cat_type in ("income","expense") else "expense")
                db.add(cat); db.commit(); db.refresh(cat); created_cats += 1

            # basic de-dupe: same user/date/amount/description
            exists = (
                db.query(models.Transaction)
                .filter(models.Transaction.user_id==user.id,
                        models.Transaction.date==date,
                        models.Transaction.amount==amount,
                        models.Transaction.description==desc)
                .first()
            )
            if exists:
                continue

            t = models.Transaction(
                user_id=user.id,
                category_id=cat.id,
                date=date,
                amount=amount,
                description=desc
            )
            db.add(t); created_tx += 1

    db.commit(); db.close()
    print(f"Imported: {created_tx} transactions, created {created_cats} categories")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python -m tools.import_csv <path-to-csv>")
        raise SystemExit(1)
    main(sys.argv[1])
