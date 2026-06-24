"""
CEO Busy Day Workflow Test.

Scenario:

Leadership Review
Board Meeting
Customer Escalation
Investor Call
Vendor Review
Internal Sync

Validates:

Calendar
↓
Priority Engine
↓
Decision Engine
↓
Briefing Engine
"""

from datetime import datetime

from src.models.meetings import Meeting
from src.models.conflict_result import (
    ConflictResult,
)

from src.services.graph_services import (
    GraphService,
)

from src.services.priority_services import (
    PriorityService,
)

from src.services.decision_services import (
    DecisionService,
)

from src.services.briefing_services import (
    BriefingService,
)


def banner(
    title: str,
) -> None:

    print("\n")
    print("=" * 80)
    print(title)
    print("=" * 80)


def build_meeting(
    event: dict,
) -> Meeting:

    return Meeting(
        event_id=event["id"],
        subject=event["subject"],
        organizer=event["organizer"],
        start_time=datetime.fromisoformat(
            event["start"]
        ),
        end_time=datetime.fromisoformat(
            event["end"]
        ),
        meeting_type=event[
            "meeting_type"
        ],
        requires_ceo=event.get(
            "requires_ceo",
            False,
        ),
        is_protected=event.get(
            "is_protected",
            False,
        ),
        external_attendees=[],
    )


def test_ceo_busy_day_flow(
    mocker,
):

    banner(
        "CEO BUSY DAY WORKFLOW TEST"
    )

    # ==================================================
    # Mock Outlook Calendar
    # ==================================================

    mock_calendar = [
        {
            "id": "EVT001",
            "subject": "Leadership Review",
            "organizer": "leadership@company.com",
            "start": "2026-06-15T08:00:00",
            "end": "2026-06-15T09:00:00",
            "meeting_type": "LEADERSHIP",
        },
        {
            "id": "EVT002",
            "subject": "Board Meeting",
            "organizer": "board@company.com",
            "start": "2026-06-15T09:00:00",
            "end": "2026-06-15T10:00:00",
            "meeting_type": "BOARD",
            "requires_ceo": True,
            "is_protected": True,
        },
        {
            "id": "EVT003",
            "subject": "Customer Escalation",
            "organizer": "customer@contoso.com",
            "start": "2026-06-15T10:00:00",
            "end": "2026-06-15T11:00:00",
            "meeting_type": "CUSTOMER",
        },
        {
            "id": "EVT004",
            "subject": "Investor Call",
            "organizer": "investor@fund.com",
            "start": "2026-06-15T11:00:00",
            "end": "2026-06-15T12:00:00",
            "meeting_type": "BOARD",
        },
        {
            "id": "EVT005",
            "subject": "Vendor Review",
            "organizer": "vendor@partner.com",
            "start": "2026-06-15T14:00:00",
            "end": "2026-06-15T15:00:00",
            "meeting_type": "VENDOR",
        },
        {
            "id": "EVT006",
            "subject": "Internal Sync",
            "organizer": "ops@company.com",
            "start": "2026-06-15T16:00:00",
            "end": "2026-06-15T17:00:00",
            "meeting_type": "INTERNAL",
        },
    ]

    mocker.patch.object(
        GraphService,
        "get_today_events",
        return_value=mock_calendar,
    )

    graph = GraphService()

    events = (
        graph.get_today_events()
    )

    banner(
        "STEP 1: CALENDAR EVENTS"
    )

    print(
        f"Meetings Retrieved : "
        f"{len(events)}"
    )

    meetings = []
    responses = []
    conflicts = []

    # ==================================================
    # Process Meetings
    # ==================================================

    for event in events:

        meeting = build_meeting(
            event
        )

        meetings.append(
            meeting
        )

        print(
            f"\nProcessing : "
            f"{meeting.subject}"
        )

        conflict = (
            ConflictResult(
                has_conflict=False,
                primary_meeting_id=
                    meeting.event_id,
                conflicting_meeting_id="",
                overlap_minutes=0,
                conflict_reason=
                    "No conflict detected",
            )
        )

        conflicts.append(
            conflict
        )

        priority = (
            PriorityService
            .calculate_priority(
                meeting
            )
        )

        print(
            f"Priority Score : "
            f"{priority.score}"
        )

        print(
            f"Priority Level : "
            f"{priority.priority_level}"
        )

        decision = (
            DecisionService
            .evaluate(
                meeting=meeting,
                priority_score=priority,
                conflict_result=conflict,
                invitation_id=(
                    f"INV_"
                    f"{meeting.event_id}"
                ),
            )
        )

        responses.append(
            decision
        )

        print(
            f"Decision       : "
            f"{decision.action}"
        )

    # ==================================================
    # Generate Briefing
    # ==================================================

    banner(
        "STEP 2: EXECUTIVE BRIEFING"
    )

    briefing = (
        BriefingService
        .generate_briefing(
            meetings=meetings,
            responses=responses,
            conflicts=conflicts,
        )
    )

    print(
        f"Briefing Date  : "
        f"{briefing.briefing_date}"
    )

    print(
        f"Meetings       : "
        f"{len(briefing.meetings)}"
    )

    print(
        "\nExecutive Summary"
    )

    print(
        "-" * 50
    )

    print(
        briefing.summary
    )

    print(
        "\nRecommendations"
    )

    for item in (
        briefing.recommendations
    ):
        print(
            f" • {item}"
        )

    # ==================================================
    # Validations
    # ==================================================

    assert (
        len(meetings)
        == 6
    )

    assert (
        len(responses)
        == 6
    )

    board_meeting = next(
        m
        for m in meetings
        if m.subject
        == "Board Meeting"
    )

    board_response = next(
        r
        for r in responses
        if r.meeting_id
        == board_meeting.event_id
    )

    assert (
        board_response.action
        == "Accept"
    )

    assert briefing is not None

    banner(
        "TC003 PASSED"
    )

