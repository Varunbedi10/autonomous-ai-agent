# Autonomous AI Agent System (Python)

This project implements a **memory-driven autonomous AI agent** that can safely plan and execute real-world actions using tools.  
The focus is **system design and reliability**, not prompt engineering.

---

## What This Agent Does

- Converts natural-language goals into multi-step plans
- Selects tools dynamically at runtime
- Enforces strict tool input/output contracts
- Verifies real-world side effects (e.g., file creation)
- Retries failed steps using input refinement
- Learns from past failures using long-term memory

---

## Architecture
User Goal
↓
Planner (LLM)
↓
Executor
├── Tool Selector
├── Input Refiner
├── Verifier
├── Short-Term Memory
└── Long-Term Memory
↓
Verified Tool Execution


Each component is isolated and extensible.

---

## Tools Implemented

- **echo** — safe debugging tool  
- **file_reader** — reads JSON from disk  
- **json_transformer** — deterministic JSON transformation  
- **file_writer** — writes structured JSON to disk (schema-validated)

All tools expose explicit input schemas and return structured outputs.

---

## Safety & Verification

- Tool execution is never trusted blindly
- Invalid inputs are blocked before execution
- Outputs are verified for correctness
- Side effects are validated (e.g., file existence)
- Failures trigger retries and memory-aware refinement

---

## Example Workflow

**Goal**

**Behavior**
1. Read JSON file
2. Transform content deterministically
3. Write verified output to disk

No hardcoded paths. No manual wiring.

---

## Tech Stack

- Python
- Large Language Models (Transformers / HuggingFace)
- Pydantic (schema validation)
- Custom agent runtime
- File system tools

---

## What This Project Demonstrates

- Autonomous system engineering
- Tool-based agent design
- Schema-driven safety
- Failure recovery with memory
- Verified real-world execution

This is **not** a chatbot or prompt demo.

---
