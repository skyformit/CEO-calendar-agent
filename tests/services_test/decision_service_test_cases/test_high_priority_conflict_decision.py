from datetime import datetime
from datetime import timedelta
from datetime import timezone

from src.models.meetings import Meeting
from src.models.priority_score import PriorityScore
from src.models.conflict_result import ConflictResult
from src.services.decision_services import DecisionService


def test_high_priority_conflict_decision():

    meeting = Meeting(
        event_id="BOARD-001",
        subject="Board of Directors Meeting",
        organizer="chairman@ecead.ae",
        start_time=datetime.now(timezone.utc),
        end_time=datetime.now(timezone.utc) + timedelta(hours=2),
        meeting_type="BOARD",
        requires_ceo=False,
        is_protected=False,
    )

    priority_score = PriorityScore(
        meeting_id="BOARD-001",
        invitation_id=None,
        score=75,
        priority_level="High",
        scoring_factors=[],
        decision_reason="Board meeting with high priority",
        meeting_type="BOARD",
        organizer_email="chairman@ecead.ae",
        requires_ceo=False,
        is_protected=False,
        has_conflict=True,
        recommended_action="Accept",
        confidence_score=0.95,
    )

    conflict_result = ConflictResult(
        has_conflict=True,
        primary_meeting_id="BOARD-001",
        conflicting_meeting_id="CUSTOMER-001",
        overlap_minutes=60,
        conflict_reason="Overlap with Customer Meeting",
    )

    response = DecisionService.evaluate(
        meeting=meeting,
        priority_score=priority_score,
        conflict_result=conflict_result,
    )

    print("\n" + "=" * 80)
    print("HIGH PRIORITY CONFLICT DECISION TEST")
    print("=" * 80)

    print(f"Meeting: {meeting.subject}")
    print(f"Priority Score: {priority_score.score}")
    print(f"Priority Level: {priority_score.priority_level}")
    print(f"Conflict: {conflict_result.has_conflict}")

    print(f"\nAction: {response.action}")
    print(f"Reason: {response.decision_reason}")

    assert response.action in [
        "Accept",
        "Review",
        "Tentative",
    ]

    assert response.action != "Decline"

    assert len(response.decision_reason) > 0