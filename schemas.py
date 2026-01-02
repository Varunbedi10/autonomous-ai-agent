# schemas.py

from pydantic import BaseModel, Field
from typing import List


class Plan(BaseModel):
    """
    Strict schema for an agent plan.
    If the LLM output does not match this,
    it is considered INVALID.
    """
    goal: str = Field(..., description="The user's original goal")
    steps: List[str] = Field(
        ...,
        min_items=1,
        description="Ordered, atomic steps to achieve the goal"
    )

# schemas.py (append this)

class ToolSelection(BaseModel):
    tool_name: str = Field(..., description="Name of the tool to use")
    tool_input: dict = Field(..., description="Input arguments for the tool")

class VerificationResult(BaseModel):
    success: bool
    reason: str
