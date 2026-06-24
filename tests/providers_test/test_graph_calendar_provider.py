from src.services.graph_services import (
    GraphService,
)

from src.providers.calendar.graph_calendar_provider import (
    GraphCalendarProvider,
)


def test_get_today_events():

    graph_service = (
        GraphService()
    )

    provider = (
        GraphCalendarProvider(
            graph_service
        )
    )

    events = (
        provider.get_today_events()
    )

    assert isinstance(
        events,
        list,
    )