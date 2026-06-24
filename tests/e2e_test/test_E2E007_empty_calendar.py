# tests/e2e_test/test_E2E007_empty_calendar.py

from unittest.mock import Mock

from src.workflows.ceo_calendar_workflow import (
    CEOCalendarWorkflow,
)

from tests.e2e_test.mock_data.e2e_empty import (
    EMPTY_CALENDAR_EVENTS,
)


def test_e2e_empty_calendar():

    provider = Mock()

    provider.get_today_events.return_value = (
        EMPTY_CALENDAR_EVENTS
    )

    workflow = CEOCalendarWorkflow(
        provider=provider
    )

    result = workflow.run()

    assert len(result.meetings) == 0

    assert len(result.conflicts) == 0

    assert len(result.priorities) == 0

    assert len(result.responses) == 0

    assert result.briefing is not None

    assert (
        result.briefing.total_meetings
        == 0
    )