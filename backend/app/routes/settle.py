from fastapi import APIRouter
from app.db.database import SessionLocal
from app.models.user import User
from app.models.expense import Expense
from app.models.expense_share import ExpenseShare

router = APIRouter()

@router.get("/settle/{group_id}")
def settle_group(group_id: int):

    db = SessionLocal()

    users = db.query(User).all()

    expenses = db.query(Expense).filter(
        Expense.group_id == group_id
    ).all()

    balance = {user.id: 0 for user in users}

    # STEP 1: calculate balances
    for expense in expenses:

        balance[expense.payer_id] += expense.amount_paise

        shares = db.query(ExpenseShare).filter(
            ExpenseShare.expense_id == expense.id
        ).all()

        for share in shares:
            balance[share.user_id] -= share.share_amount_paise

    # STEP 2: split into creditors and debtors
    creditors = []
    debtors = []

    for user in users:

        bal = balance[user.id]

        if bal > 0:
            creditors.append([user.id, bal])
        elif bal < 0:
            debtors.append([user.id, -bal])

    # STEP 3: greedy settlement
    i = 0
    j = 0

    transactions = []

    while i < len(debtors) and j < len(creditors):

        debtor_id, debt = debtors[i]
        creditor_id, credit = creditors[j]

        settled = min(debt, credit)

        transactions.append({
            "from": debtor_id,
            "to": creditor_id,
            "amount_paise": settled
        })

        debtors[i][1] -= settled
        creditors[j][1] -= settled

        if debtors[i][1] == 0:
            i += 1
        if creditors[j][1] == 0:
            j += 1

    return {
        "transactions": transactions
    }