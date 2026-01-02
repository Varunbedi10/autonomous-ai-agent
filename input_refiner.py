# input_refiner.py

from llm import LLM
from utils.json_extract import extract_json_object


class InputRefiner:
    def __init__(self, llm: LLM, max_retries: int = 3):
        self.llm = llm
        self.max_retries = max_retries

    # ---------- SEMANTIC VALIDATION ----------
    def _is_semantically_valid(self, tool_name: str, data: dict) -> bool:
        if not data:
            return False

        if tool_name == "echo":
            return "message" in data or "input" in data

        return True

    # ---------- MEMORY FAILURE CHECK ----------
    def _matches_known_failure(self, parsed: dict, known_failures: list) -> bool:
        """
        known_failures: list of tuples (input_json_string, reason)
        """
        failed_inputs = [f[0] for f in known_failures]
        return str(parsed) in failed_inputs

    # ---------- DETERMINISTIC FALLBACK ----------
    def _fallback_input(self, tool_name: str, step: str) -> dict:
        if tool_name == "echo":
            return {"message": "hello world"}

        return {"value": step}

    # ---------- MAIN REFINEMENT ----------
    def refine(
        self,
        step: str,
        tool_name: str,
        previous_input: dict,
        failure_reason: str,
        known_failures: list,
    ) -> dict:
        last_error = None

        for attempt in range(1, self.max_retries + 1):
            prompt = f"""
You are an input refinement engine.

The previous tool input FAILED.
Reason:
{failure_reason}

Task step:
{step}

Tool:
{tool_name}

Previous input:
{previous_input}

Known failed inputs for this step and tool:
{known_failures}

STRICT RULES:
- Output ONLY a JSON object
- No explanations
- Do NOT repeat or resemble known failed inputs
- Include meaningful keys
- For echo tool, include "message" or "input"
"""

            raw = self.llm.generate(
                prompt=prompt,
                temperature=0.0,
                max_tokens=128
            )

            try:
                parsed = extract_json_object(raw)

                if not self._is_semantically_valid(tool_name, parsed):
                    raise ValueError("Semantic validation failed")

                if self._matches_known_failure(parsed, known_failures):
                    raise ValueError("Repeated known failure input")

                return parsed

            except Exception:
                last_error = raw

        # 🔒 FINAL GUARANTEED PROGRESS
        return self._fallback_input(tool_name, step)
