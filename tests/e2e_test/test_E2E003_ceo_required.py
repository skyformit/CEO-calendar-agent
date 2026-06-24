# tests/e2e_test/test_E2E003_ceo_required.py

from unittest.mock import Mock

from src.workflows.ceo_calendar_workflow import (
    CEOCalendarWorkflow,
)

from tests.e2e_test.mock_data.e2e_ceo_required import (
    CEO_REQUIRED_EVENTS,
)


def test_e2e_ceo_required():

    provider = Mock()

    provider.get_today_events.return_value = (
        CEO_REQUIRED_EVENTS
    )

    workflow = CEOCalendarWorkflow(
        provider=provider
    )

    result = workflow.run()

    priority = result.priorities[0]

    assert priority.requires_ceo is True

    assert priority.score == 55

    assert (
        priority.recommended_action
        == "Tentative"
    )