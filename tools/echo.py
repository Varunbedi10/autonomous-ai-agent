# tools/echo.py

from tools.base import Tool


class EchoTool(Tool):

    @property
    def name(self) -> str:
        return "echo"

    @property
    def description(self) -> str:
        return "Echoes the input back as output."

    def run(self, input_data):
        return {
            "status": "success",
            "echo": input_data
        }
