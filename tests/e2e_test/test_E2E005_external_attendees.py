# tests/e2e_test/test_E2E005_external_attendees.py

from unittest.mock import Mock

from src.workflows.ceo_calendar_workflow import (
    CEOCalendarWorkflow,
)

from tests.e2e_test.mock_data.e2e_external import (
    EXTERNAL_ATTENDEE_EVENTS,
)


def test_e2e_external_attendees():

    provider = Mock()

    provider.get_today_events.return_value = (
        EXTERNAL_ATTENDEE_EVENTS
    )

    workflow = CEOCalendarWorkflow(
        provider=provider
    )

    result = workflow.run()

    priority = result.priorities[0]

    assert (
        len(priority.scoring_factors)
        >= 2
    )

    assert priority.score == 35

    assert (
        priority.recommended_action
        == "Decline"
    )