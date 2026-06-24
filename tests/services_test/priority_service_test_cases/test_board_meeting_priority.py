"""
Priority Service Test

Scenario:
Board Meeting requiring CEO attendance.

Expected:
- High or Critical priority
- Accept recommendation
- Positive score
"""

from datetime import datetime
from datetime import timedelta
from datetime import timezone

from src.models.meetings import Meeting
from src.services.priority_services import PriorityService


def test_board_meeting_priority():

    service = PriorityService()

    meeting = Meeting(
        event_id="BOARD-001",
        subject="Board of Directors Meeting",
        organizer="chairman@ecead.ae",
        organizer_name="Board Chairman",
        attendees=[
            "director1@ecead.ae",
            "director2@ecead.ae",
        ],
        external_attendees=[],
        start_time=datetime.now(timezone.utc),
        end_time=datetime.now(timezone.utc) + timedelta(hours=2),
        location="Board Room",
        meeting_type="BOARD",
        importance="High",
        requires_ceo=True,
        is_protected=False,
        has_conflict=False,
        is_recurring=False,
        status="Pending",
    )

    result = service.calculate_priority(meeting)

    print("\n" + "=" * 80)
    print("BOARD MEETING PRIORITY TEST")
    print("=" * 80)

    print(f"Meeting: {meeting.subject}")
    print(f"Meeting Type: {meeting.meeting_type}")
    print(f"Requires CEO: {meeting.requires_ceo}")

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

    assert result.priority_level in [
        "High",
        "Critical",
    ]

    assert result.requires_ceo is True

    assert result.meeting_type == "BOARD"