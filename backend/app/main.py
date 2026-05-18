from fastapi import FastAPI
import traceback

from fastapi.staticfiles import StaticFiles

from fastapi.templating import Jinja2Templates
from fastapi import Request
from fastapi.responses import HTMLResponse
from fastapi.responses import FileResponse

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

#app = FastAPI(title = "Smart Expense Splitter API")
app = FastAPI(debug=True)
app.mount("/static", StaticFiles(directory="static"), name="static")

import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

templates = Jinja2Templates(directory=os.path.join(BASE_DIR, "templates"))

app.mount(
    "/static",
    StaticFiles(directory=os.path.join(BASE_DIR, "static")),
    name="static"
)

app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)

app.include_router(user_router)
app.include_router(group_router)
app.include_router(expense_router)
app.include_router(balance_router)
app.include_router(settle_router)
app.include_router(ai_router)
app.include_router(bill_router)

@app.get("/")
def home():
    return {"message": "Smart Expense Splitter Working"}

from fastapi.responses import FileResponse
import os

@app.get("/ui")
def ui():
    return FileResponse("static/index.html")

from app.routes.balances import router as balance_router

app.include_router(balance_router)

from app.routes.settle import router as settle_router

app.include_router(settle_router)

from app.routes.ai import router as ai_router

app.include_router(ai_router)