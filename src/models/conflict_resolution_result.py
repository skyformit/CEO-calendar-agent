"""
Conflict Resolution Result Model.
"""

from pydantic import BaseModel


class ConflictResolutionResult(
    BaseModel
):
    """
    Stores conflict resolution outcome.
    """

    winning_meeting_id: str | None

    losing_meeting_ids: list[str]

    resolution_reason: str

    winner_score: int

    loser_scores: dict[
        str,
        int,
    ]