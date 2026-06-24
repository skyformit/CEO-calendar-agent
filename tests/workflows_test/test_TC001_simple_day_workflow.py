"""
TC001 - Simple Day Workflow Test.

Objective:
Validate normal calendar processing
without conflicts.

Expected Outcome:

Board Meeting       -> Review
Leadership Review   -> Decline
Vendor Review       -> Decline

Conflicts: 0
Review Required: 1
"""

from src.providers.mock_calendar_provider import (
    MockCalendarProvider,
)

from src.workflows.ceo_calendar_workflow import (
    CEOCalendarWorkflow,
)


def test_workflow_simple_day():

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
    # Basic Validation
    # =====================================

    assert result is not None

    assert (
        len(result.meetings)
        == 4
    )

    assert (
        len(result.priorities)
        == 4
    )

    assert (
        len(result.responses)
        == 4
    )

    assert (
        result.briefing
        is not None
    )

    # =====================================
    # Board Meeting Validation
    # =====================================

    board_priority = next(
        priority
        for priority
        in result.priorities
        if priority.meeting_type
        == "BOARD"
    )

    assert (
        board_priority.score
        == 80
    )

    board_response = next(
        response
        for response
        in result.responses
        if response.meeting_id
        == board_priority.meeting_id
    )

    assert (
        board_response.action
        == "Review"
    )

    # =====================================
    # Conflict Validation
    # =====================================

    assert (
        len(result.conflicts)
        == 0
    )

    # =====================================
    # Briefing Validation
    # =====================================

    assert (
        result.briefing.total_meetings
        == 4
    )

    assert (
        result.briefing.conflict_count
        == 0
    )

    assert (
        "Review Required"
        in result.briefing.summary
    )

    print(
        "\n[PASS] TC001 Validation Complete"
    )