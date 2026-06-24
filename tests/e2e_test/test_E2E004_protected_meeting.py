# tests/e2e_test/test_E2E004_protected_meeting.py

from unittest.mock import Mock

from src.workflows.ceo_calendar_workflow import (
    CEOCalendarWorkflow,
)

from tests.e2e_test.mock_data.e2e_protected import (
    PROTECTED_EVENTS,
)


def test_e2e_protected_meeting():

    provider = Mock()

    provider.get_today_events.return_value = (
        PROTECTED_EVENTS
    )

    workflow = CEOCalendarWorkflow(
        provider=provider
    )

    result = workflow.run()

    priority = result.priorities[0]

    assert priority.is_protected is True

    assert priority.score == 75

    assert (
        priority.recommended_action
        == "Accept"
    )