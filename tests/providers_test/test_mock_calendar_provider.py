from src.providers.mock_calendar_provider import (
    MockCalendarProvider,
)


def test_get_today_events():

    provider = (
        MockCalendarProvider()
    )

    events = (
        provider.get_today_events()
    )

    assert len(events) == 4

    assert (
        events[0]["meeting_type"]
        == "BOARD"
    )