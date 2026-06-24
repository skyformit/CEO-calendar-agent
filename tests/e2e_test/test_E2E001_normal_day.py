# tests/e2e_test/test_E2E001_normal_day.py

from unittest.mock import Mock

from src.workflows.ceo_calendar_workflow import (
    CEOCalendarWorkflow,
)

from tests.e2e_test.mock_data.e2e_normal_day import (
    NORMAL_DAY_EVENTS,
)


def test_e2e_normal_day():

    provider = Mock()

    provider.get_today_events.return_value = (
        NORMAL_DAY_EVENTS
    )

    workflow = CEOCalendarWorkflow(
        provider=provider
    )

    result = workflow.run()

    assert len(result.meetings) == 3

    assert len(result.conflicts) == 0

    assert len(result.priorities) == 3

    assert len(result.responses) == 3

    assert result.briefing is not None

    board_response = next(
        r
        for r in result.responses
        if r.invitation_id == "evt-001"
    )

    assert board_response.action == "Review"