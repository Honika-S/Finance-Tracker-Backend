from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database.db import SessionLocal
from models.transaction_model import Transaction
from schemas.transaction_schema import TransactionCreate

router = APIRouter(prefix="/transactions", tags=["Transactions"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# CREATE
@router.post("/")
def create_transaction(data: TransactionCreate, role: str, db: Session = Depends(get_db)):
    if role != "admin":
        raise HTTPException(status_code=403, detail="Only admin can create")

    txn = Transaction(**data.dict())
    db.add(txn)
    db.commit()
    db.refresh(txn)
    return txn

@router.get("/")
def get_transactions(
    type: str = None,
    category: str = None,
    date: str = None,   # ✅ NEW
    db: Session = Depends(get_db)
):
    query = db.query(Transaction)

    if type:
        query = query.filter(Transaction.type == type)

    if category:
        query = query.filter(Transaction.category == category)

    if date:
        query = query.filter(Transaction.date == date)  # ✅ NEW

    return query.all()

# UPDATE
@router.put("/{id}")
def update_transaction(id: int, data: TransactionCreate, role: str, db: Session = Depends(get_db)):
    if role != "admin":
        raise HTTPException(status_code=403, detail="Only admin can update")

    txn = db.query(Transaction).filter(Transaction.id == id).first()
    if not txn:
        raise HTTPException(status_code=404, detail="Transaction not found")

    for key, value in data.dict().items():
        setattr(txn, key, value)

    db.commit()
    return txn

# DELETE
@router.delete("/{id}")
def delete_transaction(id: int, role: str, db: Session = Depends(get_db)):
    if role != "admin":
        raise HTTPException(status_code=403, detail="Only admin can delete")

    txn = db.query(Transaction).filter(Transaction.id == id).first()
    if not txn:
        raise HTTPException(status_code=404, detail="Not found")

    db.delete(txn)
    db.commit()
    return {"message": "Deleted successfully"}
