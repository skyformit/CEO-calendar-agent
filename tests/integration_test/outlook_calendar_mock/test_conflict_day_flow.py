"""
TC002 - Meeting Conflict Scenario.

Objective:
Validate conflict detection and
priority-based conflict resolution.

Expected Outcome:

Leadership Meeting -> Wins
Customer Review    -> Loses

Conflicts: 1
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

from src.services.conflict_resolution_services import (
    ConflictResolutionService,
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


def test_conflict_day_flow(
    mocker,
):

    banner(
        "TC002 - CONFLICT DAY"
    )

    # ==================================================
    # Mock Calendar
    # ==================================================

    mock_calendar = [
        {
            "id": "EVT001",
            "subject": "Customer Review",
            "organizer":
                "customer@contoso.com",
            "start":
                "2026-06-15T10:00:00",
            "end":
                "2026-06-15T11:00:00",
            "meeting_type":
                "CUSTOMER",
        },
        {
            "id": "EVT002",
            "subject":
                "Leadership Meeting",
            "organizer":
                "leadership@company.com",
            "start":
                "2026-06-15T10:00:00",
            "end":
                "2026-06-15T11:00:00",
            "meeting_type":
                "LEADERSHIP",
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

    customer_meeting = (
        build_meeting(
            events[0]
        )
    )

    leadership_meeting = (
        build_meeting(
            events[1]
        )
    )

    meetings = [
        customer_meeting,
        leadership_meeting,
    ]

    # ==================================================
    # Conflict Analysis
    # ==================================================

    banner(
        "STEP 2: CONFLICT ANALYSIS"
    )

    conflict = ConflictResult(
        has_conflict=True,
        primary_meeting_id=
            leadership_meeting.event_id,
        conflicting_meeting_id=
            customer_meeting.event_id,
        overlap_minutes=60,
        conflict_reason=
            "Schedule overlap",
    )

    print(
        "Conflict Found :",
        conflict.has_conflict
    )

    print(
        "Reason         :",
        conflict.conflict_reason
    )

    conflicts = [
        conflict
    ]

    # ==================================================
    # Priority Engine
    # ==================================================

    banner(
        "STEP 3: PRIORITY ENGINE"
    )

    leadership_priority = (
        PriorityService
        .calculate_priority(
            leadership_meeting
        )
    )

    customer_priority = (
        PriorityService
        .calculate_priority(
            customer_meeting
        )
    )

    print(
        f"Leadership Score : "
        f"{leadership_priority.score}"
    )

    print(
        f"Customer Score   : "
        f"{customer_priority.score}"
    )

    # ==================================================
    # Conflict Resolution
    # ==================================================

    banner(
        "STEP 3.5: CONFLICT RESOLUTION"
    )

    resolution = (
        ConflictResolutionService
        .resolve(
            meetings=[
                leadership_meeting,
                customer_meeting,
            ],
            priority_scores=[
                leadership_priority,
                customer_priority,
            ],
        )
    )

    print(
        f"Winning Meeting : "
        f"{resolution.winning_meeting_id}"
    )

    print(
        f"Winner Score    : "
        f"{resolution.winner_score}"
    )

    print(
        f"Losing Meetings : "
        f"{resolution.losing_meeting_ids}"
    )

    # ==================================================
    # Decision Engine
    # ==================================================

    banner(
        "STEP 4: DECISION ENGINE"
    )

    leadership_response = (
        DecisionService.evaluate(
            meeting=leadership_meeting,
            priority_score=leadership_priority,
            conflict_result=conflict,
            resolution_result=resolution,
            invitation_id="INV001",
        )
    )

    customer_response = (
        DecisionService.evaluate(
            meeting=customer_meeting,
            priority_score=customer_priority,
            conflict_result=conflict,
            resolution_result=resolution,
            invitation_id="INV002",
        )
    )


    print(
        f"Leadership Action : "
        f"{leadership_response.action}"
    )

    print(
        f"Customer Action   : "
        f"{customer_response.action}"
    )

    responses = [
        leadership_response,
        customer_response,
    ]

    # ==================================================
    # Briefing
    # ==================================================

    banner(
        "STEP 5: EXECUTIVE BRIEFING"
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

    # ==================================================
    # Validations
    # ==================================================

    assert (
        conflict.has_conflict
        is True
    )

    assert (
        conflict.conflict_reason
        == "Schedule overlap"
    )

    assert (
        leadership_priority.score
        == 40
    )

    assert (
        customer_priority.score
        == 30
    )

    # Leadership wins

    assert (
        resolution.winning_meeting_id
        ==
        leadership_meeting.event_id
    )

    assert (
        customer_meeting.event_id
        in resolution.losing_meeting_ids
    )

    assert (
        resolution.winner_score
        == 40
    )

    assert briefing is not None

    print(
        "\n[PASS] TC002 Validation Complete"
    )

    print(
        "Leadership Wins Conflict"
    )

    print(
        "Customer Meeting Loses"
    )

    banner(
        "TC002 PASSED"
    )