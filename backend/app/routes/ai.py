from fastapi import APIRouter

from app.services.ai_service import parse_expense_with_ai

router = APIRouter(prefix="/ai", tags=["AI"])


@router.post("/parse-expense")
def parse_expense(payload: dict):

    user_input = payload.get("text")

    if not user_input:
        return {
            "success": False,
            "error": "Text input required"
        }

    result = parse_expense_with_ai(user_input)

    return result