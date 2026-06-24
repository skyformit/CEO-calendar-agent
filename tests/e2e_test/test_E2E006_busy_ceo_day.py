# tests/e2e_test/test_E2E006_busy_ceo_day.py

from unittest.mock import Mock

from src.workflows.ceo_calendar_workflow import (
    CEOCalendarWorkflow,
)

from tests.e2e_test.mock_data.e2e_busy_day import (
    BUSY_DAY_EVENTS,
)


def test_e2e_busy_ceo_day():

    provider = Mock()

    provider.get_today_events.return_value = (
        BUSY_DAY_EVENTS
    )

    workflow = CEOCalendarWorkflow(
        provider=provider
    )

    result = workflow.run()

    assert len(result.meetings) == 10

    assert len(result.priorities) == 10

    assert len(result.responses) == 10

    assert result.briefing is not None

    assert (
        result.briefing.total_meetings
        == 10
    )