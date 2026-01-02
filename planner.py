# planner.py

import json
from llm import LLM
from schemas import Plan
from pydantic import ValidationError


class Planner:
    def __init__(self, llm: LLM, max_retries: int = 3):
        self.llm = llm
        self.max_retries = max_retries

    def _build_prompt(self, goal: str, error: str | None = None) -> str:
        """
        Build the planner prompt.
        If there was a previous error, include it explicitly.
        """

        error_section = ""
        if error:
            error_section = f"""
Previous attempt FAILED.
Error:
{error}

You must FIX this and try again.
"""

        return f"""
You are a planning engine.

You MUST output ONLY valid JSON.
No explanations. No markdown. No extra text.

Schema:
{{
  "goal": "string",
  "steps": ["string", "string", "string"]
}}

Example (VALID OUTPUT):
{{
  "goal": "Build a REST API",
  "steps": [
    "Define API requirements",
    "Design endpoints",
    "Implement endpoints",
    "Test the API"
  ]
}}

{error_section}

Now create a plan for this goal:
{goal}
"""

    def create_plan(self, goal: str) -> Plan:
        last_error = None

        for attempt in range(1, self.max_retries + 1):
            prompt = self._build_prompt(goal, last_error)

            raw_output = self.llm.generate(
                prompt=prompt,
                temperature=0.0,
                max_tokens=128
            )

            try:
                parsed = json.loads(raw_output)
                plan = Plan(**parsed)
                return plan

            except (json.JSONDecodeError, ValidationError) as e:
                last_error = (
                    f"Attempt {attempt} failed.\n"
                    f"Raw output:\n{raw_output}\n"
                    f"Exception:\n{str(e)}"
                )

        raise RuntimeError(
            f"Planner failed after {self.max_retries} attempts.\nLast error:\n{last_error}"
        )
