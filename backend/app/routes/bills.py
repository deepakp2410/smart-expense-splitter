from fastapi import APIRouter

from app.services.bill_parser import parse_bill_text

router = APIRouter(prefix="/bill", tags=["Bill Parsing"])


@router.post("/parse")
def parse_bill(payload: dict):

    raw_text = payload.get("text")

    if not raw_text:

        return {
            "success": False,
            "error": "Bill text required"
        }

    parsed = parse_bill_text(raw_text)

    return {
        "success": True,
        "data": parsed
    }