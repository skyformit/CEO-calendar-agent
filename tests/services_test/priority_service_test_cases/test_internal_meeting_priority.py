"""
Priority Service Test

Scenario:
Standard internal meeting.

Expected:
- Internal meeting weight only
- Low priority
- Decline recommendation
"""

from datetime import datetime
from datetime import timedelta
from datetime import timezone

from src.models.meetings import Meeting
from src.services.priority_services import PriorityService


def test_internal_meeting_priority():

    service = PriorityService()

    meeting = Meeting(
        event_id="INTERNAL-001",
        subject="Weekly Team Sync",
        organizer="manager@ecead.ae",
        organizer_name="Team Manager",
        attendees=[
            "employee1@ecead.ae",
            "employee2@ecead.ae",
            "employee3@ecead.ae",
        ],
        external_attendees=[],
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
    print("INTERNAL MEETING PRIORITY TEST")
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

    assert result.score == 10

    assert result.meeting_type == "INTERNAL"

    assert len(meeting.external_attendees) == 0

    assert result.priority_level == "Low"

    assert result.recommended_action == "Decline"