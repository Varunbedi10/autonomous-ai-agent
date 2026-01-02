import json
import re


def extract_json_object(text: str) -> dict:
    """
    Extract the FIRST valid JSON object from text.
    Raises ValueError if none found.
    """

    # Match the first {...} block (non-greedy)
    match = re.search(r"\{.*?\}", text, re.DOTALL)

    if not match:
        raise ValueError("No JSON object found in text")

    json_str = match.group(0)

    parsed = json.loads(json_str)

    if not isinstance(parsed, dict) or not parsed:
        raise ValueError("Extracted JSON is empty or not an object")

    return parsed
