from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db

from app.models.user import User

from app.services.balance_service import calculate_group_balances

router = APIRouter(prefix="/balances", tags=["Balances"])


@router.get("/{group_id}")
def get_group_balances(group_id: int, db: Session = Depends(get_db)):

    balances = calculate_group_balances(db, group_id)

    result = []

    for user_id, amount in balances.items():

        user = db.query(User).filter(User.id == user_id).first()

        result.append({
            "user_id": user_id,
            "name": user.name,
            "balance_paise": amount
        })

    return result