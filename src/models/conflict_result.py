from datetime import datetime

from pydantic import BaseModel
from pydantic import Field


class ConflictResult(BaseModel):

    has_conflict: bool = Field(
        description="Conflict detected."
    )

    primary_meeting_id: str = Field(
        description="Meeting being evaluated."
    )

    conflicting_meeting_id: str | None = Field(
        default=None,
        description="Conflicting meeting."
    )

    overlap_minutes: int = Field(
        default=0,
        ge=0,
        description="Minutes of overlap."
    )

    conflict_reason: str | None = Field(
        default=None,
        description="Conflict explanation."
    )

    conflict_severity: str | None = Field(
        default=None,
        description="LOW, MEDIUM, HIGH."
    )

    protected_conflict: bool = Field(
        default=False,
        description="Conflict involves protected meeting."
    )

    ceo_mandatory_conflict: bool = Field(
        default=False,
        description="Conflict involves CEO mandatory meeting."
    )

    evaluated_at: datetime = Field(
        default_factory=datetime.utcnow
    )