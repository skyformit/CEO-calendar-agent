from datetime import datetime
from datetime import timedelta
from datetime import timezone

from src.models.meetings import Meeting
from src.models.priority_score import PriorityScore
from src.models.conflict_result import ConflictResult
from src.services.decision_services import DecisionService


def test_conflict_decision():

    meeting = Meeting(
        event_id="CUSTOMER-001",
        subject="Customer Escalation Meeting",
        organizer="sales@ecead.ae",
        start_time=datetime.now(timezone.utc),
        end_time=datetime.now(timezone.utc) + timedelta(hours=1),
        meeting_type="CUSTOMER",
        requires_ceo=False,
        is_protected=False,
    )

    priority_score = PriorityScore(
        meeting_id="CUSTOMER-001",
        invitation_id=None,
        score=45,
        priority_level="Low",
        scoring_factors=[],
        decision_reason="Customer meeting with external attendees",
        meeting_type="CUSTOMER",
        organizer_email="sales@ecead.ae",
        requires_ceo=False,
        is_protected=False,
        has_conflict=True,
        recommended_action="Decline",
        confidence_score=0.95,
    )

    conflict_result = ConflictResult(
        has_conflict=True,
        primary_meeting_id="CUSTOMER-001",
        conflicting_meeting_id="BOARD-001",
        overlap_minutes=30,
        conflict_reason="Overlap with Board Meeting",
    )

    response = DecisionService.evaluate(
        meeting=meeting,
        priority_score=priority_score,
        conflict_result=conflict_result,
    )

    print("\n" + "=" * 80)
    print("CONFLICT DECISION TEST")
    print("=" * 80)

    print(f"Meeting: {meeting.subject}")
    print(f"Conflict: {conflict_result.has_conflict}")
    print(f"Overlap Minutes: {conflict_result.overlap_minutes}")

    print(f"\nAction: {response.action}")
    print(f"Reason: {response.decision_reason}")

    assert response.action in [
        "Review",
        "Tentative",
        "Decline",
    ]

    assert (
        "conflict" in response.decision_reason.lower()
        or
        "overlap" in response.decision_reason.lower()
    )