from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.db import SessionLocal
from models.transaction_model import Transaction
from collections import defaultdict

router = APIRouter(prefix="/summary", tags=["Summary"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/")
def get_summary(db: Session = Depends(get_db)):
    transactions = db.query(Transaction).all()

    income = sum(t.amount for t in transactions if t.type == "income")
    expense = sum(t.amount for t in transactions if t.type == "expense")

    category_data = defaultdict(float)
    for t in transactions:
        category_data[t.category] += t.amount

    return {
        "total_income": income,
        "total_expense": expense,
        "balance": income - expense,
        "category_breakdown": dict(category_data)
    }