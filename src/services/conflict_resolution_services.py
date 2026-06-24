"""
Conflict Resolution Service.

Determines which meeting should
be retained when conflicts occur.
"""

from src.models.meetings import (
    Meeting,
)

from src.models.priority_score import (
    PriorityScore,
)

from src.models.conflict_resolution_result import (
    ConflictResolutionResult,
)


class ConflictResolutionService:
    """
    Resolve scheduling conflicts.
    """

    @classmethod
    def resolve(
        cls,
        meetings: list[Meeting],
        priority_scores: list[
            PriorityScore
        ],
    ) -> ConflictResolutionResult:

        if (
            not meetings
            or not priority_scores
        ):
            raise ValueError(
                "Meetings and priority scores "
                "cannot be empty."
            )

        score_lookup = {
            score.meeting_id: score
            for score in priority_scores
        }

        # ==========================================
        # Protected Meeting Tie Detection
        # ==========================================

        protected_scores = [
            score
            for score in priority_scores
            if score.is_protected
        ]

        if len(protected_scores) > 1:

            highest_score = max(
                score.score
                for score in protected_scores
            )

            highest_protected = [
                score
                for score in protected_scores
                if score.score == highest_score
            ]

            if len(highest_protected) > 1:

                return ConflictResolutionResult(
                    winning_meeting_id=None,
                    losing_meeting_ids=[],
                    resolution_reason=(
                        "Multiple protected meetings "
                        "have identical priority. "
                        "Executive review required."
                    ),
                    winner_score=highest_score,
                    loser_scores={},
                )

        # ==========================================
        # Normal Resolution
        # ==========================================

        winner = max(
            priority_scores,
            key=lambda p: p.score,
        )

        losing_ids = [
            score.meeting_id
            for score in priority_scores
            if (
                score.meeting_id
                != winner.meeting_id
            )
        ]

        loser_scores = {
            score.meeting_id: score.score
            for score in priority_scores
            if (
                score.meeting_id
                != winner.meeting_id
            )
        }

        return ConflictResolutionResult(
            winning_meeting_id=
                winner.meeting_id,

            losing_meeting_ids=
                losing_ids,

            resolution_reason=(
                "Highest priority meeting "
                "retained."
            ),

            winner_score=
                winner.score,

            loser_scores=
                loser_scores,
        )