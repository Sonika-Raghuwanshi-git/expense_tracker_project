from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import schemas, crud, database

router = APIRouter(prefix="/expenses", tags=["Expenses"])

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create_expense(expense: schemas.ExpenseCreate, db: Session = Depends(get_db)):
    # Replace user_id with actual auth logic
    return crud.add_expense(db, user_id=1, expense=expense)

@router.get("/")
def list_expenses(db: Session = Depends(get_db)):
    return crud.get_user_expenses(db, user_id=1)
