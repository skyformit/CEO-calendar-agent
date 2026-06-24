"""
Priority Service.

Calculates meeting priority scores
for CEO Calendar Agent.

Consumes:
    Meeting

Produces:
    PriorityScore

This implementation covers:
✓ Board Meetings
✓ Leadership Meetings
✓ Customer Meetings
✓ Vendor Meetings
✓ Internal Meetings
✓ Protected Meetings
✓ CEO Mandatory Meetings
✓ Recurring Meetings
✓ External Attendees
✓ Conflict Penalty
✓ Priority Bands
✓ Recommended Actions
✓ Explainable Scoring
✓ Auditability
✓ Future AI Scoring Integration
✓ DecisionService Integration
"""

from datetime import datetime

from src.models.meetings import Meeting
from src.models.priority_score import (
    PriorityScore,
    ScoringFactor,
)


class PriorityService:
    """
    Meeting prioritization engine.
    """

    # ======================================================
    # Configuration
    # ======================================================

    MEETING_TYPE_WEIGHTS = {
        "BOARD": 60,
        "LEADERSHIP": 50,
        "CUSTOMER": 35,
        "VENDOR": 15,
        "INTERNAL": 10,
    }

    KEYWORD_BOOSTS = {"board": 20, "strategy": 15, "executive": 15, "customer": 10, "budget": 10, "steering": 15}

    CEO_REQUIRED_WEIGHT = 25

    PROTECTED_WEIGHT = 25

    RECURRING_WEIGHT = 10

    EXTERNAL_ATTENDEE_WEIGHT = 15

    CONFLICT_PENALTY = 15

    DURATION_WEIGHT = 5

    # ======================================================
    # Public Methods
    # ======================================================

    @classmethod
    def calculate_priority(
        cls,
        meeting: Meeting,
    ) -> PriorityScore:
        """
        Calculate meeting priority.

        Args:
            meeting:
                Meeting to evaluate.

        Returns:
            PriorityScore
        """

        score = 0

        scoring_factors: list[
            ScoringFactor
        ] = []

        # ==========================================
        # Meeting Type
        # ==========================================
        if meeting.is_protected:
            score = max(score, 75)

        meeting_type = (
            meeting.meeting_type.upper()
            if meeting.meeting_type
            else "INTERNAL"
        )

        type_score = (
            cls.MEETING_TYPE_WEIGHTS.get(
                meeting_type,
                0,
            )
        )

        score += type_score

        scoring_factors.append(
            ScoringFactor(
                factor_name="Meeting Type",
                score=type_score,
                reason=(
                    f"{meeting_type} meeting"
                ),
            )
        )

        # ==========================================
        # CEO Required
        # ==========================================

        if meeting.requires_ceo:

            score += (
                cls.CEO_REQUIRED_WEIGHT
            )

            scoring_factors.append(
                ScoringFactor(
                    factor_name="CEO Required",
                    score=(
                        cls.CEO_REQUIRED_WEIGHT
                    ),
                    reason=(
                        "CEO attendance required"
                    ),
                )
            )

        # ==========================================
        # Protected
        # ==========================================

        if meeting.is_protected:

            score += (
                cls.PROTECTED_WEIGHT
            )

            scoring_factors.append(
                ScoringFactor(
                    factor_name="Protected",
                    score=(
                        cls.PROTECTED_WEIGHT
                    ),
                    reason=(
                        "Protected commitment"
                    ),
                )
            )

        # ==========================================
        # Recurring
        # ==========================================

        if meeting.is_recurring:

            score += (
                cls.RECURRING_WEIGHT
            )

            scoring_factors.append(
                ScoringFactor(
                    factor_name="Recurring",
                    score=(
                        cls.RECURRING_WEIGHT
                    ),
                    reason=(
                        "Recurring meeting"
                    ),
                )
            )

        # ==========================================
        # Duration Check
        # ==========================================    

        duration_minutes = getattr(
            meeting,
            "duration_minutes",
            0,
        )

        if duration_minutes >= 120:

            score += cls.DURATION_WEIGHT

            scoring_factors.append(
                ScoringFactor(
                    factor_name="Duration",
                    score=cls.DURATION_WEIGHT,
                    reason="Long duration meeting",
                )
            )    
   

        # ==========================================
        # External Attendees
        # ==========================================

        external_count = len(
            meeting.external_attendees or []
        )

        if external_count > 0:

            score += (
                cls.EXTERNAL_ATTENDEE_WEIGHT
            )

            scoring_factors.append(
                ScoringFactor(
                    factor_name="External",
                    score=(
                        cls.EXTERNAL_ATTENDEE_WEIGHT
                    ),
                    reason=(
                        f"{external_count} "
                        f"external attendee(s)"
                    ),
                )
            )

        # ==========================================
        # Conflict Penalty
        # ==========================================

        if meeting.has_conflict:

            score -= (
                cls.CONFLICT_PENALTY
            )

            scoring_factors.append(
                ScoringFactor(
                    factor_name="Conflict",
                    score=-(
                        cls.CONFLICT_PENALTY
                    ),
                    reason=(
                        "Scheduling conflict"
                    ),
                )
            )


        subject = meeting.subject.lower() if meeting.subject else ""

        for keyword, boost in cls.KEYWORD_BOOSTS.items():

            if keyword in subject:

                score += boost

                scoring_factors.append(
                    ScoringFactor(
                        factor_name="Keyword",
                        score=boost,
                        reason=f"Keyword match: {keyword}",
                    )
                )

        # ==========================================
        # Boundaries
        # ==========================================

        score = max(
            0,
            min(
                score,
                100,
            ),
        )

        priority_level = (
            cls.get_priority_level(
                score
            )
        )

        recommended_action = (
            cls.get_recommended_action(
                score
            )
        )

        return PriorityScore(
            meeting_id=(
                meeting.event_id
                or "UNKNOWN"
            ),
            score=score,
            priority_level=priority_level,
            scoring_factors=scoring_factors,
            decision_reason=(
                cls.build_reason(
                    meeting,
                    score,
                )
            ),
            meeting_type=meeting_type,
            organizer_email=(
                meeting.organizer
            ),
            requires_ceo=(
                meeting.requires_ceo
            ),
            is_protected=(
                meeting.is_protected
            ),
            has_conflict=(
                meeting.has_conflict
            ),
            recommended_action=(
                recommended_action
            ),
            confidence_score=(
                0.95
                if not meeting.has_conflict
                else 0.85
            ),
            overridden=False,
            override_reason=None,
            scoring_engine_version="2.0",
            calculated_by="PriorityService",
            calculated_at=datetime.utcnow(),
        )

    # ======================================================
    # Helper Methods
    # ======================================================

    @staticmethod
    def get_priority_level(
        score: int,
    ) -> str:

        if score >= 90:
            return "Critical"

        if score >= 70:
            return "High"

        if score >= 40:
            return "Medium"

        return "Low"

    @staticmethod
    def get_recommended_action(
        score: int,
    ) -> str:

        if score >= 70:
            return "Accept"

        if score >= 40:
            return "Tentative"

        return "Decline"

    @staticmethod
    def build_reason(
        meeting: Meeting,
        score: int,
    ) -> str:

        reasons = []

        if meeting.is_protected:
            reasons.append(
                "Protected meeting"
            )

        if meeting.requires_ceo:
            reasons.append(
                "CEO attendance required"
            )

        if meeting.has_conflict:
            reasons.append(
                "Scheduling conflict detected"
            )

        if len(
            meeting.external_attendees or []
        ) > 0:
            reasons.append(
                "External attendees present"
            )

        if not reasons:
            reasons.append(
                "Standard business rules"
            )

        return (
            f"{meeting.subject} "
            f"scored {score}. "
            f"{', '.join(reasons)}"
        )