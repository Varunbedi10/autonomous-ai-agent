# tools/json_transformer.py

from tools.base import Tool


class JsonTransformerTool(Tool):
    name = "json_transformer"
    description = (
        "Transform JSON content deterministically.\n"
        "REQUIRED INPUT SCHEMA:\n"
        "{\n"
        '  "content": { ... },\n'
        '  "operation": "uppercase_values | add_metadata"\n'
        "}"
    )

    def run(self, tool_input: dict) -> dict:
        content = tool_input.get("content")
        operation = tool_input.get("operation")

        if not isinstance(content, dict):
            return {
                "status": "error",
                "reason": "Content must be a JSON object"
            }

        if operation not in {"uppercase_values", "add_metadata"}:
            return {
                "status": "error",
                "reason": "Unsupported operation"
            }

        try:
            if operation == "uppercase_values":
                transformed = {
                    k: (v.upper() if isinstance(v, str) else v)
                    for k, v in content.items()
                }

            elif operation == "add_metadata":
                transformed = dict(content)
                transformed["_meta"] = {
                    "transformed": True
                }

            return {
                "status": "success",
                "content": transformed
            }

        except Exception as e:
            return {
                "status": "error",
                "reason": str(e)
            }
