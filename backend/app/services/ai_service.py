import json
import os

from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

genai.configure(
    api_key=os.getenv("GOOGLE_API_KEY")
)

model = genai.GenerativeModel("gemini-1.5-flash")


def parse_expense_with_ai(user_input):

    prompt = f"""
    Extract expense information from this text.

    Return ONLY valid JSON.

    JSON format:
    {{
        "payer": "string",
        "amount": number,
        "description": "string",
        "participants": ["string"]
    }}

    Expense text:
    "{user_input}"
    """

    try:

        response = model.generate_content(prompt)

        content = response.text

        content = content.replace("```json", "")
        content = content.replace("```", "")
        content = content.strip()

        parsed_data = json.loads(content)

        return {
            "success": True,
            "data": parsed_data
        }

    except Exception as e:

        return {
            "success": False,
            "error": str(e)
        }