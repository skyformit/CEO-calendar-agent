"""
Workflow Integration Test.

Validates complete workflow:

Provider
    ↓
Conflict Detection
    ↓
Priority Engine
    ↓
Conflict Resolution
    ↓
Decision Engine
    ↓
Briefing Engine
"""

from src.providers.mock_calendar_provider import (
    MockCalendarProvider,
)

from src.workflows.ceo_calendar_workflow import (
    CEOCalendarWorkflow,
)


def test_ceo_calendar_workflow():

    # =====================================
    # Provider
    # =====================================

    provider = (
        MockCalendarProvider()
    )

    # =====================================
    # Workflow
    # =====================================

    workflow = (
        CEOCalendarWorkflow(
            provider
        )
    )

    result = (
        workflow.run()
    )

    # =====================================
    # Validations
    # =====================================

    assert result is not None

    assert (
        len(
            result.meetings
        )
        == 4
    )

    assert (
        len(
            result.priorities
        )
        == 4
    )

    assert (
        len(
            result.responses
        )
        == 4
    )

    assert (
        result.briefing
        is not None
    )

    # =====================================
    # Meeting Validation
    # =====================================

    meeting_ids = [
        meeting.event_id
        for meeting
        in result.meetings
    ]

    assert (
        "EVT001"
        in meeting_ids
    )

    assert (
        "EVT002"
        in meeting_ids
    )

    # =====================================
    # Priority Validation
    # =====================================

    board_priority = next(
        priority
        for priority
        in result.priorities
        if (
            priority.meeting_id
            == "EVT001"
        )
    )

    assert (
        board_priority.score
        == 80
    )

    # =====================================
    # Response Validation
    # =====================================

    board_response = next(
        response
        for response
        in result.responses
        if (
            response.meeting_id
            == "EVT001"
        )
    )

    assert (
        board_response.action
        == "Review"
    )

    # =====================================
    # Briefing Validation
    # =====================================

    assert (
        result.briefing
        .total_meetings
        == 4
    )

    print(
        "\n[PASS] Workflow Test Passed"
    )