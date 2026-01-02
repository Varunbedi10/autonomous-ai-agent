# main.py

from llm import LLM
from planner import Planner
from executor import Executor
from tools.registry import ToolRegistry
from tool_selector import ToolSelector

# Initialize LLM
llm = LLM()

# Create tool registry (TOOLS ARE AUTO-REGISTERED HERE)
registry = ToolRegistry()

# Build planner
planner = Planner(llm)

# Create plan
goal = "Read input.json, convert all text to uppercase, and save to output.json"
plan = planner.create_plan(goal)

print("PLAN:")
print(plan)

# Tool selector (uses registry descriptions)
selector = ToolSelector(llm, registry.list_tools())

# Executor
executor = Executor(plan, registry, selector)
results = executor.run()

print("\nEXECUTION RESULTS:")
for step, result in results.items():
    print(f"Step {step}: {result}")
