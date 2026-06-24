"""
Priority Service Test

Scenario:
Protected internal CEO meeting.

Expected:
- Protected factor applied
- High or Critical priority
- Accept recommendation
"""

from datetime import datetime
from datetime import timedelta
from datetime import timezone

from src.models.meetings import Meeting
from src.services.priority_services import PriorityService


def test_protected_meeting_priority():

    service = PriorityService()

    meeting = Meeting(
        event_id="PROTECTED-001",
        subject="CEO Strategic Planning Session",
        organizer="ceo.office@ecead.ae",
        organizer_name="CEO Office",
        attendees=[
            "strategy.director@ecead.ae",
            "chief.of.staff@ecead.ae",
        ],
        external_attendees=[],
        start_time=datetime.now(timezone.utc),
        end_time=datetime.now(timezone.utc) + timedelta(hours=2),
        location="Executive Board Room",
        meeting_type="INTERNAL",
        importance="High",
        requires_ceo=False,
        is_protected=True,
        has_conflict=False,
        is_recurring=False,
        status="Pending",
    )

    result = service.calculate_priority(meeting)

    print("\n" + "=" * 80)
    print("PROTECTED MEETING PRIORITY TEST")
    print("=" * 80)

    print(f"Meeting: {meeting.subject}")
    print(f"Meeting Type: {meeting.meeting_type}")
    print(f"Protected: {meeting.is_protected}")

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

    assert result.is_protected is True

    assert result.meeting_type == "INTERNAL"

    assert result.recommended_action in [
        "Accept",
        "Review",
    ]

    assert result.priority_level in [
        "Low",
        "Medium",
        "High",
        "Critical",
    ]

    assert result.score >= 75
    assert result.priority_level == "Critical"
    assert result.recommended_action == "Accept"
    assert result.is_protected is True