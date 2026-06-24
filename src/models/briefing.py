"""
Daily Briefing Model.

Represents the final briefing generated
for the CEO each morning.
"""

from datetime import date
from datetime import datetime
from typing import List

from pydantic import BaseModel
from pydantic import Field

from src.models.meetings import Meeting


class Briefing(BaseModel):
    """
    CEO Daily Briefing.

    Attributes:
        briefing_date:
            Date for which the briefing
            is generated.

        generated_at:
            Timestamp when the briefing
            was generated.

        briefing_status:
            Current status of the briefing.

        total_meetings:
            Total meetings scheduled
            for the day.

        conflict_count:
            Number of scheduling
            conflicts detected.

        meetings:
            Meetings included in
            the briefing.

        summary:
            Executive summary of
            the day's agenda.

        recommendations:
            Suggested actions or
            preparation notes.
    """

    # ==========================================================
    # Briefing Metadata
    # ==========================================================

    briefing_date: date = Field(
        description="Briefing date."
    )

    generated_at: datetime = Field(
        default_factory=datetime.utcnow,
        description="Briefing generation timestamp."
    )

    briefing_status: str = Field(
        default="Generated",
        description=(
            "Briefing status such as "
            "Generated, Sent, Failed, Archived."
        )
    )

    # ==========================================================
    # Briefing Statistics
    # ==========================================================

    total_meetings: int = Field(
        default=0,
        ge=0,
        description="Total scheduled meetings."
    )

    conflict_count: int = Field(
        default=0,
        ge=0,
        description="Detected scheduling conflicts."
    )

    # ==========================================================
    # Meeting Information
    # ==========================================================

    meetings: List[Meeting] = Field(
        default_factory=list,
        description="Meetings included in briefing."
    )

    # ==========================================================
    # Executive Summary
    # ==========================================================

    summary: str = Field(
        default="",
        description="Executive summary."
    )

    recommendations: List[str] = Field(
        default_factory=list,
        description="Recommended actions."
    )