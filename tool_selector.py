# tool_selector.py

import json
from pydantic import ValidationError
from schemas import ToolSelection
from llm import LLM


class ToolSelector:
    def __init__(self, llm: LLM, available_tools: dict):
        """
        available_tools: {tool_name: description}
        """
        self.llm = llm
        self.available_tools = available_tools

    def select_tool(self, step: str) -> ToolSelection:
        prompt = f"""
You are a tool selection engine.

You MUST output EXACTLY ONE JSON OBJECT.
DO NOT output a list.
DO NOT wrap the object in an array.
DO NOT add explanations or markdown.

Available tools:
{json.dumps(self.available_tools, indent=2)}

Schema (SINGLE OBJECT ONLY):
{{
  "tool_name": "string",
  "tool_input": {{ }}
}}

Task step:
{step}
"""

        raw_output = self.llm.generate(
            prompt=prompt,
            temperature=0.0,
            max_tokens=128
        )

        try:
            parsed = json.loads(raw_output)

            # 🔒 HARD TYPE GUARD (NON-NEGOTIABLE)
            if not isinstance(parsed, dict):
                raise ValueError(
                    f"Tool selector returned invalid JSON type: {type(parsed)}. "
                    f"Expected a JSON object.\nRaw output:\n{raw_output}"
                )

            return ToolSelection(**parsed)

        except (json.JSONDecodeError, ValidationError, ValueError) as e:
            raise ValueError(
                f"Invalid tool selection output.\nRaw output:\n{raw_output}"
            ) from e
