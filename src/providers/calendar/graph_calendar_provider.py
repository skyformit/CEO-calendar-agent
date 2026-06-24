"""
Microsoft Graph Calendar Provider.

Provides calendar data using the
Microsoft Graph Service.
"""

from src.providers.calendar_provider import (
    CalendarProvider,
)

from src.services.graph_services import (
    GraphService,
)


class GraphCalendarProvider(
    CalendarProvider
):
    """
    Calendar provider backed by
    Microsoft Graph.
    """

    def __init__(
        self,
        graph_service: GraphService,
    ) -> None:
        """
        Initialize provider.

        Args:
            graph_service:
                Microsoft Graph service.
        """

        self.graph_service = (
            graph_service
        )

    def get_today_events(
        self,
        ) -> list[dict]:
        """
        Retrieve today's calendar events.

        Returns:
            list[dict]:
                Raw Microsoft Graph events.
        """

        return (
            self.graph_service
            .get_today_events()
        )