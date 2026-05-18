from collections import defaultdict

from app.models.expense import Expense
from app.models.expense_share import ExpenseShare


def calculate_group_balances(db, group_id):

    balances = defaultdict(int)

    expenses = db.query(Expense).filter(
        Expense.group_id == group_id
    ).all()

    for expense in expenses:

        # payer gets credited
        balances[expense.payer_id] += expense.amount_paise

        shares = db.query(ExpenseShare).filter(
            ExpenseShare.expense_id == expense.id
        ).all()

        for share in shares:

            # participant owes money
            balances[share.user_id] -= share.share_amount_paise

    return balances