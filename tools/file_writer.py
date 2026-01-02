# tools/file_writer.py

import json
import os
from tools.base import Tool


class FileWriterTool(Tool):
    name = "file_writer"
    description = (
    "Write structured JSON content to a file.\n"
    "REQUIRED INPUT SCHEMA:\n"
    "{\n"
    '  "path": "string",\n'
    '  "content": { "key": "value", ... }\n'
    "}"
)


    def run(self, tool_input: dict) -> dict:
        """
        tool_input schema:
        {
            "path": "string",
            "content": { ... }
        }
        """

        path = tool_input.get("path")
        content = tool_input.get("content")

        # 🔒 Input validation
        if not isinstance(path, str) or not path:
            return {
                "status": "error",
                "reason": "Invalid or missing file path"
            }

        if not isinstance(content, dict):
            return {
                "status": "error",
                "reason": "Content must be a JSON object"
            }

        try:
            directory = os.path.dirname(path)

            if directory:
                os.makedirs(directory, exist_ok=True)

            # 🔁 IDEMPOTENCY: overwrite is safe & deterministic
            with open(path, "w", encoding="utf-8") as f:
                json.dump(content, f, indent=2)

            return {
                "status": "success",
                "path": path,
                "bytes_written": os.path.getsize(path)
            }

        except Exception as e:
            return {
                "status": "error",
                "reason": str(e)
            }
