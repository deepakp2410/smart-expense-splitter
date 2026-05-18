from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db

from app.models.user import User

from app.services.settle_service import minimize_transactions

router = APIRouter(prefix="/settle", tags=["Settle Up"])


@router.get("/{group_id}")
def settle_group(group_id: int, db: Session = Depends(get_db)):

    settlements = minimize_transactions(db, group_id)

    result = []

    for settlement in settlements:

        from_user = db.query(User).filter(
            User.id == settlement["from_user"]
        ).first()

        to_user = db.query(User).filter(
            User.id == settlement["to_user"]
        ).first()

        result.append({
            "from": from_user.name,
            "to": to_user.name,
            "amount_paise": settlement["amount_paise"]
        })

    return result