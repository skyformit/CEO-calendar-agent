from datetime import datetime
from datetime import timedelta
from datetime import timezone

from src.models.meetings import Meeting
from src.models.priority_score import PriorityScore
from src.services.decision_services import DecisionService


def test_protected_meeting_decision():

    meeting = Meeting(
        event_id="PROTECTED-001",
        subject="CEO Strategy Session",
        organizer="ceo.office@ecead.ae",
        start_time=datetime.now(timezone.utc),
        end_time=datetime.now(timezone.utc) + timedelta(hours=1),
        meeting_type="INTERNAL",
        is_protected=True,
    )

    priority_score = PriorityScore(
        meeting_id="PROTECTED-001",
        score=5,
        priority_level="Low",
        scoring_factors=[],
        decision_reason="Test",
        meeting_type="INTERNAL",
        organizer_email="ceo.office@ecead.ae",
        requires_ceo=False,
        is_protected=True,
        has_conflict=False,
        recommended_action="Decline",
        confidence_score=0.95,
    )

    response = DecisionService.evaluate(
        meeting=meeting,
        priority_score=priority_score,
    )

    print("\n" + "=" * 80)
    print("PROTECTED DECISION TEST")
    print("=" * 80)

    print(f"Action: {response.action}")
    print(f"Reason: {response.decision_reason}")

    assert response.action == "Accept"

    assert (
        "Protected meeting"
        in response.decision_reason
    )