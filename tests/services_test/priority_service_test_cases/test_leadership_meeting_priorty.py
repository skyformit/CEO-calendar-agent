from datetime import datetime
from datetime import timedelta

from src.models.meetings import Meeting
from src.services.priority_services import (
    PriorityService,
)


def test_leadership_meeting_priority():

    print("\n" + "=" * 80)
    print("LEADERSHIP MEETING PRIORITY TEST")
    print("=" * 80)

    meeting = Meeting(
        event_id="MEET-001",
        subject="Executive Leadership Review",
        organizer="ceo@company.com",
        start_time=datetime.now(),
        end_time=datetime.now() + timedelta(hours=1),
        meeting_type="LEADERSHIP",
        requires_ceo=True,
        is_protected=False,
        is_recurring=False,
        has_conflict=False,
        external_attendees=[],
    )

    priority = (
        PriorityService
        .calculate_priority(
            meeting
        )
    )

    print(
        f"Meeting: "
        f"{meeting.subject}"
    )

    print(
        f"Meeting Type: "
        f"{meeting.meeting_type}"
    )

    print(
        f"Requires CEO: "
        f"{meeting.requires_ceo}"
    )

    print(
        f"\nPriority Score: "
        f"{priority.score}"
    )

    print(
        f"Priority Level: "
        f"{priority.priority_level}"
    )

    print(
        f"Recommended Action: "
        f"{priority.recommended_action}"
    )

    print(
        f"Decision Reason: "
        f"{priority.decision_reason}"
    )

    print("\nScoring Factors:")

    for factor in (
        priority.scoring_factors
    ):

        print(
            f" - {factor.factor_name}: "
            f"{factor.score} "
            f"({factor.reason})"
        )

    assert (
        priority.score >= 75
    )

    assert (
        priority.priority_level
        in ["High", "Critical"]
    )

    assert (
        priority.recommended_action
        == "Accept"
    )