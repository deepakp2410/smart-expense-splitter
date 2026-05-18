from pydantic import BaseModel, field_validator
from typing import List

from app.schemas.expense_share_schema import ExpenseShareCreate

class ExpenseCreate(BaseModel):
    group_id: int
    payer_id: int

    amount_paise: int

    description: str
    currency: str = "INR"

    shares: List[ExpenseShareCreate]

    @field_validator("amount_paise")
    @classmethod
    def amount_must_be_positive(cls, value):
        if value <= 0:
            raise ValueError("Amount must be positive")
        return value