# tests/e2e_test/test_E2E008_invalid_event.py

from unittest.mock import Mock

from src.workflows.ceo_calendar_workflow import (
    CEOCalendarWorkflow,
)

from tests.e2e_test.mock_data.e2e_invalid import (
    INVALID_EVENTS,
)


def test_e2e_invalid_event():

    provider = Mock()

    provider.get_today_events.return_value = (
        INVALID_EVENTS
    )

    workflow = CEOCalendarWorkflow(
        provider=provider
    )

    result = workflow.run()

    # Invalid event skipped
    assert len(result.meetings) == 1

    assert (
        result.meetings[0].event_id
        == "evt-801"
    )

    assert len(result.priorities) == 1

    assert len(result.responses) == 1

    assert result.briefing is not None