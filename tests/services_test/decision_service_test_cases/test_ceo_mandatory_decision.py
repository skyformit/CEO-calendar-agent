from datetime import datetime
from datetime import timedelta
from datetime import timezone

from src.models.meetings import Meeting
from src.models.priority_score import PriorityScore
from src.services.decision_services import DecisionService


def test_ceo_mandatory_decision():

    meeting = Meeting(
        event_id="CEO-001",
        subject="Board Strategy Review",
        organizer="chairman@ecead.ae",
        start_time=datetime.now(timezone.utc),
        end_time=datetime.now(timezone.utc) + timedelta(hours=1),
        meeting_type="BOARD",
        requires_ceo=True,
    )

    priority_score = PriorityScore(
        meeting_id="CEO-001",
        invitation_id=None,
        score=75,
        priority_level="High",
        scoring_factors=[],
        decision_reason="CEO attendance required",
        meeting_type="BOARD",
        organizer_email="chairman@ecead.ae",
        requires_ceo=True,
        is_protected=False,
        has_conflict=False,
        recommended_action="Accept",
        confidence_score=0.95,
    )

    response = DecisionService.evaluate(
        meeting=meeting,
        priority_score=priority_score,
    )

    print("\n" + "=" * 80)
    print("CEO MANDATORY DECISION TEST")
    print("=" * 80)

    print(f"Meeting: {meeting.subject}")
    print(f"Requires CEO: {meeting.requires_ceo}")
    print(f"Priority Score: {priority_score.score}")

    print(f"\nAction: {response.action}")
    print(f"Reason: {response.decision_reason}")

    assert response.action == "Accept"

    assert (
        "CEO"
        in response.decision_reason
        or
        "ceo"
        in response.decision_reason.lower()
    )