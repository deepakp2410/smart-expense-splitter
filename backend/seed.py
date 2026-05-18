from app.db.database import SessionLocal
from app.models.user import User
from app.models.group import Group
from app.models.expense import Expense
from app.models.expense_share import ExpenseShare

db = SessionLocal()

# USERS
users = [
    User(name="Deepak", email="deepak@gmail.com"),
    User(name="Aman", email="aman@gmail.com"),
    User(name="Priya", email="priya@gmail.com"),
    User(name="Rahul", email="rahul@gmail.com"),
    User(name="Sneha", email="sneha@gmail.com"),
    User(name="Karan", email="karan@gmail.com"),
    User(name="Riya", email="riya@gmail.com"),
    User(name="Vikram", email="vikram@gmail.com"),
]

db.add_all(users)
db.commit()

# GROUPS
groups = [
    Group(name="Goa Trip"),
    Group(name="Flat Expenses"),
    Group(name="Office Lunch")
]

db.add_all(groups)
db.commit()

# SAMPLE EXPENSES
expenses_data = [
    ("Dinner", 240000, 1, 1),
    ("Taxi", 150000, 2, 1),
    ("Breakfast", 90000, 3, 1),
    ("Groceries", 300000, 4, 2),
    ("Electricity Bill", 450000, 5, 2),
    ("Internet", 120000, 6, 2),
    ("Pizza Party", 180000, 7, 3),
    ("Coffee", 60000, 8, 3),
]

for desc, amount, payer_id, group_id in expenses_data:

    expense = Expense(
        description=desc,
        amount_paise=amount,
        payer_id=payer_id,
        group_id=group_id,
        currency="INR"
    )

    db.add(expense)
    db.commit()
    db.refresh(expense)

    split_amount = amount // 3

    shares = [
        ExpenseShare(
            expense_id=expense.id,
            user_id=1,
            share_amount_paise=split_amount
        ),
        ExpenseShare(
            expense_id=expense.id,
            user_id=2,
            share_amount_paise=split_amount
        ),
        ExpenseShare(
            expense_id=expense.id,
            user_id=3,
            share_amount_paise=split_amount
        )
    ]

    db.add_all(shares)
    db.commit()

print("Seed data inserted successfully")