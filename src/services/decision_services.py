"""
Decision Service.

Determines the final action for a meeting
based on priority score, conflicts,
and business rules.
"""

from datetime import datetime
from uuid import uuid4

from src.models.conflict_result import (
    ConflictResult,
)

from src.models.meetings import Meeting

from src.models.conflict_resolution_result import (
    ConflictResolutionResult,
)

from src.models.priority_score import (
    PriorityScore,
)

from src.models.response import (
    Response,
)


class DecisionService:
    """
    Determines the final response
    for a meeting invitation.
    """

    @classmethod
    def evaluate(
        cls,
        meeting: Meeting,
        priority_score: PriorityScore,
        conflict_result: ConflictResult | None = None,
        resolution_result: (
            ConflictResolutionResult | None
        ) = None,
        invitation_id: str | None = None,
    ) -> Response:
        """
        Generate final meeting decision.
        """

        action = "Decline"

        decision_reason = ""

        confidence_score = (
            priority_score.confidence_score
        )

        meeting_type = (
            meeting.meeting_type.upper()
            if meeting.meeting_type
            else "INTERNAL"
        )

            # ==================================================
        # Protected vs Protected Tie
        # ==================================================

        if (
            resolution_result
            and resolution_result.winning_meeting_id is None
            and meeting.is_protected
        ):

            action = "Review"

            decision_reason = (
                "Protected meeting conflicts "
                "with another protected meeting. "
                "Executive review required."
            )

        # ==================================================
        # Protected Conflict
        # ==================================================

        elif (
            conflict_result
            and conflict_result.protected_conflict
            and not meeting.is_protected
        ):

            action = "Decline"

            decision_reason = (
                "Conflicts with a protected meeting."
            )

        # ==================================================
        # Protected Meeting
        # ==================================================

        elif meeting.is_protected:

            action = "Accept"

            decision_reason = (
                "Protected meeting automatically accepted."
            )

        # ==================================================
        # CEO Mandatory Conflict
        # ==================================================

        elif (
            conflict_result
            and conflict_result.ceo_mandatory_conflict
        ):

            action = "Review"

            decision_reason = (
                "Conflicts with another "
                "CEO mandatory meeting."
            )

        # ==================================================
        # Conflict Resolution Winner
        # ==================================================

        elif resolution_result:

            if (
                meeting.event_id
                ==
                resolution_result.winning_meeting_id
            ):

                if priority_score.score >= 40:

                    action = "Accept"

                    decision_reason = (
                        "Highest priority meeting "
                        "within conflicting group."
                    )

                else:

                    action = "Review"

                    decision_reason = (
                        "Won conflict resolution "
                        "but priority remains low. "
                        "Executive review required."
                    )

            elif (
                meeting.event_id
                in resolution_result.losing_meeting_ids
            ):

                action = "Decline"

                decision_reason = (
                    "Lower priority meeting "
                    "within conflicting group."
                )


        # ==================================================
        # CEO Required
        # ==================================================

        elif meeting.requires_ceo:

            if priority_score.score >= 75:

                action = "Accept"

                decision_reason = (
                    "CEO attendance required."
                )

            else:

                action = "Tentative"

                decision_reason = (
                    "CEO attendance required "
                    "but priority below "
                    "automatic acceptance threshold."
                )

        # ==================================================
        # Conflict Evaluation
        # ==================================================

        elif (
            conflict_result
            and conflict_result.has_conflict
        ):

            if (
                conflict_result.conflict_severity
                == "HIGH"
            ):

                action = "Review"

                decision_reason = (
                    "High severity scheduling "
                    "conflict detected."
                )

            elif priority_score.score >= 50:

                action = "Tentative"

                decision_reason = (
                    "Conflict detected. "
                    "Tentative pending review."
                )

            else:

                action = "Decline"

                decision_reason = (
                    "Conflict detected and "
                    "meeting priority is low."
                )

        # ==================================================
        # Leadership Meetings
        # ==================================================

        elif meeting_type == "LEADERSHIP":

            if priority_score.score >= 70:

                action = "Accept"

                decision_reason = (
                    "Leadership meeting "
                    "with high priority."
                )

            else:

                action = "Review"

                decision_reason = (
                    "Leadership meeting "
                    "requires review."
                )

        # ==================================================
        # Priority Evaluation
        # ==================================================

        else:

            if priority_score.score >= 75:

                action = "Accept"

                decision_reason = (
                    "High-priority meeting."
                )

            elif priority_score.score >= 40:

                action = "Tentative"

                decision_reason = (
                    "Medium-priority meeting."
                )

            else:

                action = "Decline"

                decision_reason = (
                    "Low-priority meeting."
                )

        # ==================================================
        # Response Message
        # ==================================================

        response_message = (
            f"Meeting '{meeting.subject}' "
            f"has been marked as "
            f"{action}. "
            f"{decision_reason}"
        )

        # ==================================================
        # Create Response
        # ==================================================

        return Response(
            response_id=str(
                uuid4()
            ),
            invitation_id=(
                invitation_id
                or "UNKNOWN"
            ),
            meeting_id=(
                meeting.event_id
                or "UNKNOWN"
            ),
            action=action,
            decision_reason=decision_reason,
            confidence_score=confidence_score,
            response_message=response_message,
            status="Pending",
            graph_request_id=None,
            error_message=None,
            overridden=False,
            override_reason=None,
            overridden_by=None,
            created_at=datetime.utcnow(),
            processed_at=None,
            decision_engine_version="2.0",
            generated_by="DecisionService",
        )

    @classmethod
    def requires_manual_review(
        cls,
        response: Response,
    ) -> bool:
        """
        Returns True if executive review
        is required.
        """

        return (
            response.action
            == "Review"
        )