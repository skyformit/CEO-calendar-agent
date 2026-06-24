# tests/e2e_test/test_E2E002_conflict_day.py

from unittest.mock import Mock

from src.workflows.ceo_calendar_workflow import (
    CEOCalendarWorkflow,
)

from tests.e2e_test.mock_data.e2e_conflict_day import (
    CONFLICT_DAY_EVENTS,
)


def test_e2e_conflict_day():

    provider = Mock()

    provider.get_today_events.return_value = (
        CONFLICT_DAY_EVENTS
    )

    workflow = CEOCalendarWorkflow(
        provider=provider
    )

    result = workflow.run()

    assert len(result.meetings) == 2

    assert len(result.conflicts) > 0

    assert len(result.resolutions) == 1

    resolution = result.resolutions[0]

    assert (
        resolution.winning_meeting_id
        == "evt-102"
    )

    assert result.briefing.conflict_count == 2