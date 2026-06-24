"""
Board Meeting Priority Workflow Test.

Validates:

Mock Calendar
    ↓
Meeting Creation
    ↓
Priority Calculation
    ↓
Decision Generation
    ↓
Briefing Generation
"""

from datetime import datetime

from src.models.meetings import Meeting

from src.models.conflict_result import (
    ConflictResult,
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

from src.services.graph_services import (
    GraphService,
)


def banner(
    title: str,
) -> None:

    print("\n")
    print("=" * 80)
    print(title)
    print("=" * 80)


def build_meeting_from_event(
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
        requires_ceo=event[
            "requires_ceo"
        ],
        is_protected=event[
            "is_protected"
        ],
        external_attendees=[],
    )


def test_board_meeting_priority(
    mocker,
):

    banner(
        "BOARD MEETING PRIORITY TEST"
    )

    # ==================================================
    # Mock Outlook Event
    # ==================================================

    mock_calendar = [
        {
            "id": "EVT001",
            "subject":
                "Board Strategy Session",
            "organizer":
                "chairman@company.com",
            "start":
                "2026-06-15T09:00:00",
            "end":
                "2026-06-15T10:00:00",
            "meeting_type":
                "BOARD",
            "requires_ceo":
                True,
            "is_protected":
                True,
        }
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

    assert len(events) == 1

    banner(
        "STEP 1: CALENDAR EVENT"
    )

    print(
        "Meetings Retrieved :",
        len(events)
    )

    meeting = (
        build_meeting_from_event(
            events[0]
        )
    )

    print(
        "Subject            :",
        meeting.subject
    )

    print(
        "Meeting Type       :",
        meeting.meeting_type
    )

    print(
        "CEO Required       :",
        meeting.requires_ceo
    )

    print(
        "Protected          :",
        meeting.is_protected
    )

    # ==================================================
    # Conflict Analysis
    # ==================================================

    banner(
        "STEP 2: CONFLICT ANALYSIS"
    )

    conflict = ConflictResult(
        has_conflict=False,
        primary_meeting_id=
            meeting.event_id,
        conflicting_meeting_id="",
        overlap_minutes=0,
        conflict_reason=
            "No conflict detected",
    )

    print(
        "Conflict Found     :",
        conflict.has_conflict
    )

    print(
        "Reason             :",
        conflict.conflict_reason
    )

    # ==================================================
    # Priority
    # ==================================================

    banner(
        "STEP 3: PRIORITY ENGINE"
    )

    priority = (
        PriorityService
        .calculate_priority(
            meeting
        )
    )

    print(
        "Priority Score     :",
        priority.score
    )

    print(
        "Priority Level     :",
        priority.priority_level
    )

    print(
        "\nScoring Factors"
    )

    for factor in (
        priority.scoring_factors
    ):

        print(
            f" • "
            f"{factor.factor_name}"
            f" = "
            f"{factor.score}"
        )

    # ==================================================
    # Decision
    # ==================================================

    banner(
        "STEP 4: DECISION ENGINE"
    )

    decision = (
        DecisionService
        .evaluate(
            meeting=meeting,
            priority_score=priority,
            conflict_result=conflict,
            invitation_id="INV001",
        )
    )

    print(
        "Action             :",
        decision.action
    )

    print(
        "Confidence         :",
        decision.confidence_score
    )

    print(
        "Reason             :",
        decision.decision_reason
    )

    # ==================================================
    # Briefing
    # ==================================================

    banner(
        "STEP 5: BRIEFING"
    )

    briefing = (
        BriefingService
        .generate_briefing(
            meetings=[
                meeting
            ],
            responses=[
                decision
            ],
            conflicts=[
                conflict
            ],
        )
    )

    print(
        "Briefing Date      :",
        briefing.briefing_date
    )

    print(
        "Total Meetings     :",
        len(
            briefing.meetings
        )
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

    # ==================================================
    # Assertions
    # ==================================================

    # Validate Meeting Setup

    assert (
        meeting.meeting_type
        == "BOARD"
    )

    assert (
        meeting.requires_ceo
        is True
    )

    assert (
        meeting.is_protected
        is True
    )

    # Validate Conflict Analysis

    assert (
        conflict.has_conflict
        is False
    )

    # Validate Priority Calculation

    assert (
        priority.score
        == 100
    ), (
        f"Expected priority score 100 "
        f"but got {priority.score}"
    )

    assert (
        priority.priority_level
        == "Critical"
    ), (
        f"Expected Critical "
        f"but got "
        f"{priority.priority_level}"
    )

    # Validate Decision

    assert (
        decision.action
        == "Accept"
    ), (
        f"Expected Accept "
        f"but got "
        f"{decision.action}"
    )

    # Validate Briefing

    assert (
        len(
            briefing.meetings
        )
        == 1
    )

    assert briefing is not None

    print(
        "\n[PASS] TC004 Validation Complete"
    )

    print(
        "Expected Score    : 100"
    )

    print(
        f"Actual Score      : "
        f"{priority.score}"
    )

    print(
        "Expected Level    : Critical"
    )

    print(
        f"Actual Level      : "
        f"{priority.priority_level}"
    )

    print(
        "Expected Decision : Accept"
    )

    print(
        f"Actual Decision   : "
        f"{decision.action}"
    )