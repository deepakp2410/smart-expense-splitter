from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db

from app.models.expense import Expense
from app.models.expense_share import ExpenseShare

from app.schemas.expense_schema import ExpenseCreate

router = APIRouter(prefix="/expenses", tags=["Expenses"])


@router.post("/")
def create_expense(expense: ExpenseCreate, db: Session = Depends(get_db)):

    total_shares = sum(
        share.share_amount_paise
        for share in expense.shares
    )

    if total_shares != expense.amount_paise:
        raise HTTPException(
            status_code=400,
            detail="Split amounts must equal total expense amount"
        )

    db_expense = Expense(
        group_id=expense.group_id,
        payer_id=expense.payer_id,
        amount_paise=expense.amount_paise,
        description=expense.description,
        currency=expense.currency
    )

    db.add(db_expense)
    db.commit()
    db.refresh(db_expense)

    for share in expense.shares:

        db_share = ExpenseShare(
            expense_id=db_expense.id,
            user_id=share.user_id,
            share_amount_paise=share.share_amount_paise
        )

        db.add(db_share)

    db.commit()

    return {
        "message": "Expense created successfully",
        "expense_id": db_expense.id
    }