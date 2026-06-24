"""
Graph Calendar Provider.

Microsoft Graph API
Outlook Calendar
Exchange Online
"""

from src.providers.calendar_provider import CalendarProvider


class GraphCalendarProvider(CalendarProvider):
    """
    Microsoft Graph calendar source.
    """

    def get_today_events(self) -> list[dict]:
        """
        Return mock calendar events as placeholder for future integration.
        
        Future Implementation:
        - Real Outlook Events
        - Graph Authentication
        - Calendar Sync
        """
        mock_calendar_events = [
            {
                "id": "EVT001",
                "subject": "Board Meeting",
                "organizer": "board@company.com",
                "start": "2026-06-15T09:00:00",
                "end": "2026-06-15T10:00:00",
                "meeting_type": "BOARD",
            },
            {
                "id": "EVT002",
                "subject": "Leadership Review",
                "organizer": "leadership@company.com",
                "start": "2026-06-15T11:00:00",
                "end": "2026-06-15T12:00:00",
                "meeting_type": "LEADERSHIP",
            },
            {
                "id": "EVT003",
                "subject": "Customer Escalation",
                "organizer": "customer@contoso.com",
                "start": "2026-06-15T14:00:00",
                "end": "2026-06-15T15:00:00",
                "meeting_type": "CUSTOMER",
            },
            {
                "id": "EVT004",
                "subject": "Vendor Review",
                "organizer": "vendor@partner.com",
                "start": "2026-06-15T16:00:00",
                "end": "2026-06-15T17:00:00",
                "meeting_type": "VENDOR",
            },
        ]
        return mock_calendar_events
