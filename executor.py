# executor.py

from typing import Dict, Any
from schemas import Plan
from tools.registry import ToolRegistry
from tool_selector import ToolSelector
from verifier import Verifier
from memory.short_term import ShortTermMemory
from memory.long_term import LongTermMemory
from input_refiner import InputRefiner


class Executor:
    def __init__(
        self,
        plan: Plan,
        registry: ToolRegistry,
        selector: ToolSelector,
    ):
        self.plan = plan
        self.registry = registry
        self.selector = selector
        self.verifier = Verifier()

        self.short_memory = ShortTermMemory()
        self.long_memory = LongTermMemory()
        self.input_refiner = InputRefiner(self.selector.llm)

        self.current_step_index = 0
        self.results: Dict[int, Any] = {}

    def has_next_step(self) -> bool:
        return self.current_step_index < len(self.plan.steps)

    def get_current_step(self) -> str:
        return self.plan.steps[self.current_step_index]

    def execute_current_step(self):
        step = self.get_current_step()
        max_retries = 2
        attempt = 0
        selection = None
        verification = None

        while attempt <= max_retries:

            # ===== ATTEMPT 0: MEMORY-AWARE FIRST TRY =====
            if attempt == 0:
                selection = self.selector.select_tool(step)

                known_failures = self.long_memory.fetch_failure_inputs(
                    step=step,
                    tool=selection.tool_name
                )

                if known_failures:
                    selection.tool_input = self.input_refiner.refine(
                        step=step,
                        tool_name=selection.tool_name,
                        previous_input=selection.tool_input,
                        failure_reason="Known past failures exist",
                        known_failures=known_failures,
                    )

            # ===== RETRIES: MEMORY-DRIVEN REFINEMENT =====
            else:
                known_failures = self.long_memory.fetch_failure_inputs(
                    step=step,
                    tool=selection.tool_name
                )

                selection.tool_input = self.input_refiner.refine(
                    step=step,
                    tool_name=selection.tool_name,
                    previous_input=selection.tool_input,
                    failure_reason=verification.reason,
                    known_failures=known_failures,
                )

            # ===== HARD SCHEMA GUARD (CRITICAL) =====
            if selection.tool_name == "file_writer":
                if not isinstance(selection.tool_input, dict):
                    verification = self.verifier.verify(
                        step=step,
                        tool=selection.tool_name,
                        tool_input=selection.tool_input,
                        tool_output={
                            "status": "error",
                            "reason": "Tool input must be a JSON object"
                        }
                    )
                    attempt += 1
                    continue

                if "path" not in selection.tool_input or "content" not in selection.tool_input:
                    verification = self.verifier.verify(
                        step=step,
                        tool=selection.tool_name,
                        tool_input=selection.tool_input,
                        tool_output={
                            "status": "error",
                            "reason": "Missing required fields: path, content"
                        }
                    )
                    attempt += 1
                    continue

            # ===== TOOL EXECUTION =====
            tool = self.registry.get(selection.tool_name)
            output = tool.run(selection.tool_input)

            # ===== VERIFICATION =====
            verification = self.verifier.verify(
                step=step,
                tool=selection.tool_name,
                tool_input=selection.tool_input,
                tool_output=output
            )

            # ===== RECORD =====
            attempt_record = {
                "attempt": attempt + 1,
                "step": step,
                "tool": selection.tool_name,
                "input": selection.tool_input,
                "output": output,
                "verified": verification.success,
                "verification_reason": verification.reason,
            }

            self.results.setdefault(self.current_step_index, []).append(attempt_record)

            # ===== MEMORY =====
            self.short_memory.add_event(attempt_record)

            self.long_memory.store(
                step=step,
                tool=selection.tool_name,
                tool_input=selection.tool_input,
                success=verification.success,
                reason=verification.reason
            )

            if verification.success:
                break

            attempt += 1

        self.current_step_index += 1

    def run(self):
        while self.has_next_step():
            self.execute_current_step()

        return self.results
