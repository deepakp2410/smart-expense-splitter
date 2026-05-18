'''from fastapi import FastAPI

from app.routes.users import router as user_router
from app.routes.groups import router as group_router

app = FastAPI()

app.include_router(user_router)
app.include_router(group_router)

@app.get("/")
def home():
    return {"message": "Working"}'''

'''from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Working"}


'''









# This file is the main entry point for the FastAPI application. It sets up the database, imports models and routes, and defines the API endpoints.
from fastapi import FastAPI

from app.db.database import engine, Base

from app.models.user import User
from app.models.group import Group
from app.models.expense import Expense
from app.models.expense_share import ExpenseShare

from app.routes.users import router as user_router
from app.routes.groups import router as group_router
from app.routes.expenses import router as expense_router
from app.routes.balances import router as balance_router
from app.routes.settle import router as settle_router
from app.routes.ai import router as ai_router
from app.routes.bills import router as bill_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title = "Smart Expense Splitter API")

app.include_router(user_router)
app.include_router(group_router)
app.include_router(expense_router)
app.include_router(balance_router)
app.include_router(settle_router)
app.include_router(ai_router)
app.include_router(bill_router)

@app.get("/")
def home():
    return {"message": "Smart Expense Splitter API"}