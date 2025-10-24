from sqlalchemy.orm import Session
from ..database import SessionLocal, engine, Base
from ..models import User, Category, Transaction
from ..utils.hashing import hash_password
from datetime import date, timedelta
import random

def ensure_schema():
    Base.metadata.create_all(bind=engine)

def generate():
    ensure_schema()
    db: Session = SessionLocal()
    try:
        user = db.query(User).filter(User.email=="demo@example.com").first()
        if not user:
            user = User(email="demo@example.com", password_hash=hash_password("password"))
            db.add(user); db.commit(); db.refresh(user)
        # categories
        names = [("Salary","income"),("Food","expense"),("Rent","expense"),("Entertainment","expense"),
                 ("Transport","expense"),("Utilities","expense")]
        cats = {}
        for name, typ in names:
            c = db.query(Category).filter_by(user_id=user.id, name=name).first()
            if not c:
                c = Category(user_id=user.id, name=name, type=typ)
                db.add(c); db.commit(); db.refresh(c)
            cats[name] = c

        # transactions
        today = date.today()
        random.seed(42)
        # income monthly salary
        for m in range(12):
            d = date(today.year, (m+1), 1)
            t = Transaction(user_id=user.id, category_id=cats["Salary"].id, date=d, amount=2200.00, description="Monthly salary")
            db.add(t)
        # 200 random expenses
        options = ["Food","Rent","Entertainment","Transport","Utilities"]
        for i in range(200):
            # random day in the year
            month = random.randint(1,12)
            day = random.randint(1,28)
            d = date(today.year, month, day)
            cat = random.choice(options)
            amt = {
                "Food": random.uniform(5,40),
                "Rent": 900.0,
                "Entertainment": random.uniform(5,60),
                "Transport": random.uniform(2,25),
                "Utilities": random.uniform(20,120),
            }[cat]
            # rent only once per month
            if cat=="Rent" and day!=1: 
                amt = 0
            if amt>0:
                t = Transaction(user_id=user.id, category_id=cats[cat].id, date=d, amount=round(amt,2), description=f"{cat} spend")
                db.add(t)
        db.commit()
        print("Sample data generated. User demo@example.com password password")
    finally:
        db.close()

if __name__ == "__main__":
    generate()
