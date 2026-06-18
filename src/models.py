from typing import Literal
from pydantic import BaseModel, Field

class FailureAnalysis(BaseModel):
    model_config = {"extra": "forbid"}

    failure_type: Literal[
        "Infrastructure",
        "Application",
        "Network",
        "Unknown"
    ]

    severity: Literal[
        "Low",
        "Medium",
        "High",
        "Critical"
    ]

    confidence: int = Field(ge=0, le=100)

    probable_cause: str
    suggested_owner: str



class FailureResult(BaseModel):
    analysis: FailureAnalysis
    suggested_owner: str
    runbook: str
    known_issue: str | None = None
    knowledge: str | None = None


class ToolSelection(BaseModel):
    tools: list[str]