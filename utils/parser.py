import json
import re

def safe_parse(text: str) -> dict:
    """
    Safely parse LLM JSON output.
    Handles:
    - ```json ... ``` blocks
    - Extra text before/after JSON
    - Minor formatting issues
    """

    try:
        # 1. Remove markdown code blocks (```json ... ```)
        text = re.sub(r"```json|```", "", text, flags=re.IGNORECASE).strip()

        # 2. Extract JSON part (first {...} block)
        json_match = re.search(r"\{.*\}", text, re.DOTALL)

        if json_match:
            json_str = json_match.group()
        else:
            raise ValueError("No JSON found")

        # 3. Load JSON safely
        parsed = json.loads(json_str)

        return parsed

    except Exception as e:
        print("Parsing Error:", e)

        # 4. Fallback (very important)
        return {
            "score": 5,
            "issues": ["Parsing failed or invalid JSON"],
            "suggestions": ["Ensure proper JSON format in response"]
        }