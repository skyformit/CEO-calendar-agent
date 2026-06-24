from src.config.container import ServiceContainer

from src.services.calendar_service import (
    CalendarService,
)

from src.services.priority_services import (
    PriorityService,
)

from src.services.conflict_services import (
    ConflictService,
)

from src.services.decision_services import (
    DecisionService,
)

from src.services.response_service import (
    ResponseService,
)


def test_real_event_response_workflow():

    print("\n" + "=" * 80)
    print("REAL EVENT RESPONSE WORKFLOW TEST")
    print("=" * 80)

    # --------------------------------------------------
    # Get Real Outlook Events
    # --------------------------------------------------

    provider = (
        ServiceContainer
        .get_calendar_provider()
    )

    raw_events = (
        provider.get_today_events()
    )

    meetings = (
        CalendarService.parse_events(
            raw_events
        )
    )

    print(
        f"\nMeetings Found: "
        f"{len(meetings)}"
    )

    assert len(meetings) > 0

    # --------------------------------------------------
    # Use First Real Meeting
    # --------------------------------------------------

    meeting = meetings[0]

    print("\n" + "=" * 80)
    print("SELECTED MEETING")
    print("=" * 80)

    print(
        f"Subject: "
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
        f"Protected: "
        f"{meeting.is_protected}"
    )

    # --------------------------------------------------
    # Priority
    # --------------------------------------------------

    priority_service = (
        PriorityService()
    )

    priority_score = (
        priority_service
        .calculate_priority(
            meeting
        )
    )

    print("\n" + "=" * 80)
    print("PRIORITY")
    print("=" * 80)

    print(
        f"Score: "
        f"{priority_score.score}"
    )

    print(
        f"Level: "
        f"{priority_score.priority_level}"
    )

    # --------------------------------------------------
    # Conflict Detection
    # --------------------------------------------------

    conflict_service = (
        ConflictService()
    )

    conflicts = (
        conflict_service
        .detect_all_conflicts(
            meetings
        )
    )

    conflict_result = next(
        (
            conflict
            for conflict in conflicts
            if conflict.primary_meeting_id
            == meeting.event_id
        ),
        None,
    )

    print("\n" + "=" * 80)
    print("CONFLICT")
    print("=" * 80)

    print(
        f"Conflict Found: "
        f"{conflict_result is not None}"
    )

    # --------------------------------------------------
    # Decision
    # --------------------------------------------------

    response = (
        DecisionService.evaluate(
            meeting=meeting,
            priority_score=priority_score,
            conflict_result=conflict_result,
        )
    )

    print("\n" + "=" * 80)
    print("DECISION")
    print("=" * 80)

    print(
        f"Action: "
        f"{response.action}"
    )

    print(
        f"Reason: "
        f"{response.decision_reason}"
    )

    # --------------------------------------------------
    # Execute Response
    # AUTO_RESPOND_ENABLED=False
    # so Outlook will NOT be updated
    # --------------------------------------------------

    response_service = (
        ResponseService()
    )

    result = (
        response_service.execute(
            response
        )
    )

    print("\n" + "=" * 80)
    print("EXECUTION RESULT")
    print("=" * 80)

    print(
        f"Executed: "
        f"{result}"
    )

    assert result is True