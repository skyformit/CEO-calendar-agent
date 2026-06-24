"""
Integration Test:
GraphService
    ↓
GraphCalendarProvider
    ↓
CalendarService
    ↓
Meeting
"""

import json

from src.services.graph_services import GraphService
from src.providers.calendar.graph_calendar_provider import GraphCalendarProvider
from src.services.calendar_service import CalendarService
from src.utils.datetime_utils import to_ist


def test_calendar_service_integration():

    print("\n" + "=" * 80)
    print("GRAPH CALENDAR INTEGRATION TEST")
    print("=" * 80)

    # --------------------------------------------------
    # Initialize Services
    # --------------------------------------------------

    graph_service = GraphService()
    provider = GraphCalendarProvider(graph_service)

    # --------------------------------------------------
    # Fetch Events
    # --------------------------------------------------

    raw_events = provider.get_today_events()

    print(f"\nRaw Events Retrieved: {len(raw_events)}")

    # --------------------------------------------------
    # Print First Raw Event
    # --------------------------------------------------

    if raw_events:

        print("\n" + "=" * 80)
        print("FIRST RAW EVENT")
        print("=" * 80)

        print(
            json.dumps(
                raw_events[0],
                indent=4,
                default=str,
            )
        )

    else:

        print("\nNo events returned from Microsoft Graph.")

    # --------------------------------------------------
    # Parse Events
    # --------------------------------------------------

    meetings = CalendarService.parse_events(raw_events)

    print("\n" + "=" * 80)
    print("PARSED MEETINGS")
    print("=" * 80)

    print(f"\nMeetings Found: {len(meetings)}")

    # --------------------------------------------------
    # Print Parsed Meetings
    # --------------------------------------------------

    for idx, meeting in enumerate(meetings, start=1):

        print(f"\nMeeting #{idx}")
        print(f"Subject: {meeting.subject}")
        print(f"Organizer: {meeting.organizer}")

        print(f"UTC Start Time: {meeting.start_time}")
        print(f"UTC End Time: {meeting.end_time}")

        print(f"IST Start Time: {to_ist(meeting.start_time)}")
        print(f"IST End Time: {to_ist(meeting.end_time)}")

        print(f"Status: {meeting.status}")
        print(f"Location: {meeting.location}")
        print(f"Timezone: {meeting.timezone}")

        print(f"Recurring: {meeting.is_recurring}")
        print(f"Recurrence Pattern: {meeting.recurrence_pattern}")

        print(f"Attendees: {meeting.attendees}")
        print(f"External Attendees: {meeting.external_attendees}")

        print(f"Meeting Link: {meeting.meeting_link}")
        print(f"Event Web Link: {meeting.event_web_link}")

    # --------------------------------------------------
    # Assertions
    # --------------------------------------------------

    assert isinstance(meetings, list)
    assert len(meetings) > 0

    first_meeting = meetings[0]

    assert first_meeting.subject is not None
    assert first_meeting.organizer is not None
    assert first_meeting.start_time is not None
    assert first_meeting.end_time is not None