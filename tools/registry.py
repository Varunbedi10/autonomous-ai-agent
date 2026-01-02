# tools/registry.py

from typing import Dict
from tools.base import Tool
from tools.file_writer import FileWriterTool
from tools.echo import EchoTool
from tools.file_reader import FileReaderTool
from tools.json_transformer import JsonTransformerTool



class ToolRegistry:
    def __init__(self):
        self._tools: Dict[str, Tool] = {}

        # ✅ REGISTER ALL TOOLS HERE
        self.register(EchoTool())
        self.register(FileWriterTool())
        self.register(FileReaderTool())
        self.register(JsonTransformerTool())


    def register(self, tool: Tool):
        if tool.name in self._tools:
            raise ValueError(f"Tool '{tool.name}' is already registered")

        self._tools[tool.name] = tool

    def get(self, tool_name: str) -> Tool:
        if tool_name not in self._tools:
            raise KeyError(f"Tool '{tool_name}' not found")

        return self._tools[tool_name]

    def list_tools(self) -> Dict[str, str]:
        """
        Returns tool name -> description mapping
        """
        return {
            name: tool.description
            for name, tool in self._tools.items()
        }
