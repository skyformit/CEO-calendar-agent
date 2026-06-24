"""
Priority Service Test

Scenario:
Internal meeting with external attendees.

Expected:
- External attendee scoring applied
- Positive score
- Decision generated
"""

from datetime import datetime
from datetime import timedelta
from datetime import timezone

from src.models.meetings import Meeting
from src.services.priority_services import PriorityService


def test_external_attendee_priority():

    service = PriorityService()

    meeting = Meeting(
        event_id="EXT-001",
        subject="Partner Strategy Discussion",
        organizer="manager@ecead.ae",
        organizer_name="Department Manager",
        attendees=[
            "manager@ecead.ae",
            "architect@ecead.ae",
            "partner@microsoft.com",
            "consultant@accenture.com",
        ],
        external_attendees=[
            "partner@microsoft.com",
            "consultant@accenture.com",
        ],
        start_time=datetime.now(timezone.utc),
        end_time=datetime.now(timezone.utc) + timedelta(hours=1),
        location="Microsoft Teams",
        meeting_type="INTERNAL",
        importance="Normal",
        requires_ceo=False,
        is_protected=False,
        has_conflict=False,
        is_recurring=False,
        status="Pending",
    )

    result = service.calculate_priority(meeting)

    print("\n" + "=" * 80)
    print("EXTERNAL ATTENDEE PRIORITY TEST")
    print("=" * 80)

    print(f"Meeting: {meeting.subject}")
    print(f"Meeting Type: {meeting.meeting_type}")
    print(f"External Attendees: {len(meeting.external_attendees)}")

    print(f"\nPriority Score: {result.score}")
    print(f"Priority Level: {result.priority_level}")
    print(f"Recommended Action: {result.recommended_action}")
    print(f"Decision Reason: {result.decision_reason}")

    print("\nScoring Factors:")

    for factor in result.scoring_factors:

        print(
            f" - {factor.factor_name}: "
            f"{factor.score} "
            f"({factor.reason})"
        )

    assert result.score > 0

    assert len(meeting.external_attendees) == 2

    assert result.meeting_type == "INTERNAL"

    assert any(
        factor.factor_name == "External"
        for factor in result.scoring_factors
    )

    assert result.score == 40
    assert result.priority_level == "Medium"
    assert result.recommended_action == "Tentative"