"""
Graph Calendar Integration Test.

Workflow:

Mock Outlook Calendar
        ↓
Graph Service
        ↓
Calendar Service
        ↓
Conflict Service
        ↓
Priority Service
        ↓
Decision Service
        ↓
Briefing Service
"""

from datetime import datetime
from unittest.mock import MagicMock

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

from src.models.conflict_result import (
    ConflictResult,
)


def banner(
    title: str,
) -> None:

    print("\n")
    print("=" * 80)
    print(title)
    print("=" * 80)


def build_meeting_from_graph(
    graph_event: dict,
) -> Meeting:
    """
    Convert Graph event to Meeting.
    """

    return Meeting(
        event_id=graph_event["id"],
        subject=graph_event["subject"],
        organizer=(
            graph_event["organizer"]
        ),
        start_time=datetime.fromisoformat(
            graph_event["start"]
        ),
        end_time=datetime.fromisoformat(
            graph_event["end"]
        ),
        meeting_type=graph_event[
            "meeting_type"
        ],
        requires_ceo=graph_event.get(
            "requires_ceo",
            False,
        ),
        is_protected=graph_event.get(
            "is_protected",
            False,
        ),
        external_attendees=[],
    )


def build_conflict(
    meeting: Meeting,
) -> ConflictResult:

    return ConflictResult(
        has_conflict=False,
        primary_meeting_id=(
            meeting.event_id
        ),
        conflicting_meeting_id="",
        overlap_minutes=0,
        conflict_reason=(
            "No conflict detected"
        ),
    )


def test_graph_calendar_flow(
    mocker,
):

    banner(
        "GRAPH CALENDAR INTEGRATION TEST"
    )

    # =====================================================
    # MOCK OUTLOOK EVENTS
    # =====================================================

    mock_events = [
        {
            "id": "EVT001",
            "subject": (
                "Board Strategy Session"
            ),
            "organizer": (
                "board@company.com"
            ),
            "start": (
                "2026-06-15T09:00:00"
            ),
            "end": (
                "2026-06-15T10:00:00"
            ),
            "meeting_type": "BOARD",
            "requires_ceo": True,
            "is_protected": True,
        },
        {
            "id": "EVT002",
            "subject": (
                "Customer Escalation"
            ),
            "organizer": (
                "customer@contoso.com"
            ),
            "start": (
                "2026-06-15T11:00:00"
            ),
            "end": (
                "2026-06-15T12:00:00"
            ),
            "meeting_type": "CUSTOMER",
            "requires_ceo": False,
            "is_protected": False,
        },
        {
            "id": "EVT003",
            "subject": (
                "Vendor Review"
            ),
            "organizer": (
                "vendor@partner.com"
            ),
            "start": (
                "2026-06-15T14:00:00"
            ),
            "end": (
                "2026-06-15T15:00:00"
            ),
            "meeting_type": "VENDOR",
            "requires_ceo": False,
            "is_protected": False,
        },
    ]

    # =====================================================
    # MOCK GRAPH
    # =====================================================

    mocker.patch.object(
        GraphService,
        "get_today_events",
        return_value=mock_events,
    )

    graph_service = (
        GraphService()
    )

    events = (
        graph_service
        .get_today_events()
    )

    print(
        f"\nRetrieved "
        f"{len(events)} "
        f"meetings from Outlook"
    )

    meetings = []

    responses = []

    conflicts = []

    # =====================================================
    # PROCESS EACH MEETING
    # =====================================================

    for event in events:

        banner(
            f"PROCESSING "
            f"{event['subject']}"
        )

        meeting = (
            build_meeting_from_graph(
                event
            )
        )

        meetings.append(
            meeting
        )

        print(
            f"Meeting Type : "
            f"{meeting.meeting_type}"
        )

        print(
            f"Organizer    : "
            f"{meeting.organizer}"
        )

        # ==============================================
        # Conflict Analysis
        # ==============================================

        conflict = (
            build_conflict(
                meeting
            )
        )

        conflicts.append(
            conflict
        )

        print(
            f"Conflict     : "
            f"{conflict.has_conflict}"
        )

        # ==============================================
        # Priority
        # ==============================================

        priority = (
            PriorityService
            .calculate_priority(
                meeting
            )
        )

        print(
            f"Priority     : "
            f"{priority.score}"
        )

        print(
            f"Level        : "
            f"{priority.priority_level}"
        )

        # ==============================================
        # Decision
        # ==============================================

        response = (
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
            response
        )

        print(
            f"Decision     : "
            f"{response.action}"
        )

    # =====================================================
    # BRIEFING
    # =====================================================

    banner(
        "EXECUTIVE BRIEFING"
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
        f"Date          : "
        f"{briefing.briefing_date}"
    )

    print(
        f"Meetings      : "
        f"{len(briefing.meetings)}"
    )

    print(
        "\nSummary"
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

    # =====================================================
    # VALIDATION
    # =====================================================

    assert (
        len(meetings)
        == 3
    )

    assert (
        len(responses)
        == 3
    )

    assert briefing is not None

    banner(
        "TEST PASSED"
    )