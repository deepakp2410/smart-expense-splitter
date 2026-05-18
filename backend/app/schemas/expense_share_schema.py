from pydantic import BaseModel

class ExpenseShareCreate(BaseModel):
    user_id: int
    share_amount_paise: int