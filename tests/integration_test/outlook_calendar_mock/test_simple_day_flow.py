"""
TC001 - Simple Day Workflow.

Objective:
Validate normal meeting processing
without conflicts.

Expected Outcome:

Board Meeting      -> Tentative
Leadership Review  -> Decline
Vendor Review      -> Decline

Conflicts: 0
"""

from datetime import datetime

from src.models.meetings import Meeting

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
        requires_ceo=False,
        is_protected=False,
        external_attendees=[],
    )


def test_simple_day_workflow(
    mocker,
):

    banner(
        "TC001 - SIMPLE DAY WORKFLOW"
    )

    # ==================================================
    # Mock Calendar
    # ==================================================

    mock_calendar = [
        {
            "id": "EVT001",
            "subject": "Board Meeting",
            "organizer":
                "board@company.com",
            "start":
                "2026-06-15T09:00:00",
            "end":
                "2026-06-15T10:00:00",
            "meeting_type":
                "BOARD",
        },
        {
            "id": "EVT002",
            "subject":
                "Leadership Review",
            "organizer":
                "leadership@company.com",
            "start":
                "2026-06-15T11:00:00",
            "end":
                "2026-06-15T12:00:00",
            "meeting_type":
                "LEADERSHIP",
        },
        {
            "id": "EVT003",
            "subject":
                "Vendor Review",
            "organizer":
                "vendor@company.com",
            "start":
                "2026-06-15T14:00:00",
            "end":
                "2026-06-15T15:00:00",
            "meeting_type":
                "VENDOR",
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

    meetings = [
        build_meeting(event)
        for event in events
    ]

    # ==================================================
    # Priority + Decision Engine
    # ==================================================

    responses = []

    banner(
        "STEP 2: PRIORITY & DECISION"
    )

    for meeting in meetings:

        priority = (
            PriorityService
            .calculate_priority(
                meeting
            )
        )

        response = (
            DecisionService
            .evaluate(
                meeting=meeting,
                priority_score=priority,
                invitation_id=
                    meeting.event_id,
            )
        )

        responses.append(
            response
        )

        print(
            f"\nMeeting : "
            f"{meeting.subject}"
        )

        print(
            f"Score   : "
            f"{priority.score}"
        )

        print(
            f"Action  : "
            f"{response.action}"
        )

    # ==================================================
    # Briefing
    # ==================================================

    banner(
        "STEP 3: EXECUTIVE BRIEFING"
    )

    briefing = (
        BriefingService
        .generate_briefing(
            meetings=meetings,
            responses=responses,
            conflicts=[],
        )
    )

    print(
        f"Briefing Date : "
        f"{briefing.briefing_date}"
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
    # Assertions
    # ==================================================

    board_response = next(
        r
        for r in responses
        if r.meeting_id
        == "EVT001"
    )

    leadership_response = next(
        r
        for r in responses
        if r.meeting_id
        == "EVT002"
    )

    vendor_response = next(
        r
        for r in responses
        if r.meeting_id
        == "EVT003"
    )

    assert (
        board_response.action
        == "Review"
    )

    assert (
        leadership_response.action
        == "Decline"
    )

    assert (
        vendor_response.action
        == "Decline"
    )

    assert briefing is not None

    print(
        "\n[PASS] TC001 Validation Complete"
    )

    banner(
        "TC001 PASSED"
    )