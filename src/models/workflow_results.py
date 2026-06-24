"""
Workflow Result Model.
"""

from pydantic import BaseModel

from src.models.meetings import Meeting
from src.models.priority_score import (
    PriorityScore,
)
from src.models.response import (
    Response,
)
from src.models.conflict_result import (
    ConflictResult,
)
from src.models.conflict_resolution_result import (
    ConflictResolutionResult,
)
from src.models.briefing import (
    Briefing,
)


class WorkflowResult(
    BaseModel
):

    meetings: list[Meeting]

    conflicts: list[
        ConflictResult
    ]

    priorities: list[
        PriorityScore
    ]

    resolutions: list[
        ConflictResolutionResult
    ]

    responses: list[
        Response
    ]

    briefing: Briefing