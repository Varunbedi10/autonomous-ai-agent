# verifier.py

import os
from schemas import VerificationResult


class Verifier:
    def verify(
        self,
        step: str,
        tool: str,
        tool_input: dict,
        tool_output: dict
    ) -> VerificationResult:

        # ---------- GENERIC FAILURE ----------
        if tool_output.get("status") != "success":
            return VerificationResult(
                success=False,
                reason=tool_output.get("reason", "Tool execution failed")
            )

        # ---------- ECHO ----------
        if tool == "echo":
            if "echo" not in tool_output:
                return VerificationResult(
                    success=False,
                    reason="Echo output missing"
                )
            return VerificationResult(
                success=True,
                reason="Echo successful"
            )

        # ---------- FILE WRITER ----------
        if tool == "file_writer":
            path = tool_output.get("path")

            if not isinstance(path, str):
                return VerificationResult(
                    success=False,
                    reason="File path missing in output"
                )

            if not os.path.exists(path):
                return VerificationResult(
                    success=False,
                    reason="File not found after write"
                )

            return VerificationResult(
                success=True,
                reason="File written successfully"
            )

        # ---------- FILE READER ----------
        if tool == "file_reader":
            if "content" not in tool_output:
                return VerificationResult(
                    success=False,
                    reason="No content returned from file"
                )

            if not isinstance(tool_output["content"], dict):
                return VerificationResult(
                    success=False,
                    reason="File content is not valid JSON"
                )

            return VerificationResult(
                success=True,
                reason="File read successfully"
            )

        # ---------- JSON TRANSFORMER ----------
        if tool == "json_transformer":
            if "content" not in tool_output:
                return VerificationResult(
                    success=False,
                    reason="No transformed content returned"
                )

            if not isinstance(tool_output["content"], dict):
                return VerificationResult(
                    success=False,
                    reason="Transformed content is invalid"
                )

            return VerificationResult(
                success=True,
                reason="Transformation successful"
            )

        # ---------- FALLBACK ----------
        return VerificationResult(
            success=True,
            reason="Step verified successfully"
        )
