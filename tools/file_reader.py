# tools/file_reader.py

import json
import os
from tools.base import Tool


class FileReaderTool(Tool):
    name = "file_reader"
    description = (
        "Read JSON content from a file.\n"
        "REQUIRED INPUT SCHEMA:\n"
        "{\n"
        '  "path": "string"\n'
        "}"
    )

    def run(self, tool_input: dict) -> dict:
        path = tool_input.get("path")

        if not isinstance(path, str) or not path:
            return {
                "status": "error",
                "reason": "Invalid or missing file path"
            }

        if not os.path.exists(path):
            return {
                "status": "error",
                "reason": "File does not exist"
            }

        try:
            with open(path, "r", encoding="utf-8") as f:
                content = json.load(f)

            return {
                "status": "success",
                "path": path,
                "content": content
            }

        except Exception as e:
            return {
                "status": "error",
                "reason": str(e)
            }
