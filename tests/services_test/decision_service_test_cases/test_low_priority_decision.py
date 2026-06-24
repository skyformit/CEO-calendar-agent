from datetime import datetime
from datetime import timedelta
from datetime import timezone

from src.models.meetings import Meeting
from src.models.priority_score import PriorityScore
from src.services.decision_services import DecisionService


def test_low_priority_decision():

    meeting = Meeting(
        event_id="INTERNAL-001",
        subject="Weekly Internal Team Sync",
        organizer="manager@ecead.ae",
        start_time=datetime.now(timezone.utc),
        end_time=datetime.now(timezone.utc) + timedelta(hours=1),
        meeting_type="INTERNAL",
        requires_ceo=False,
        is_protected=False,
    )

    priority_score = PriorityScore(
        meeting_id="INTERNAL-001",
        invitation_id=None,
        score=5,
        priority_level="Low",
        scoring_factors=[],
        decision_reason="Standard internal meeting",
        meeting_type="INTERNAL",
        organizer_email="manager@ecead.ae",
        requires_ceo=False,
        is_protected=False,
        has_conflict=False,
        recommended_action="Decline",
        confidence_score=0.95,
    )

    response = DecisionService.evaluate(
        meeting=meeting,
        priority_score=priority_score,
    )

    print("\n" + "=" * 80)
    print("LOW PRIORITY DECISION TEST")
    print("=" * 80)

    print(f"Meeting: {meeting.subject}")
    print(f"Priority Score: {priority_score.score}")
    print(f"Priority Level: {priority_score.priority_level}")

    print(f"\nAction: {response.action}")
    print(f"Reason: {response.decision_reason}")

    assert response.action == "Decline"

    assert len(response.decision_reason) > 0