"""
Calendar Service.

Handles parsing and mapping of Microsoft Graph calendar events
to internal Meeting models.
"""

from typing import List, Dict, Any

from src.models.meetings import Meeting

from src.utils.datetime_utils import (
    parse_graph_datetime,
)


class CalendarService:
    """
    Service for parsing calendar events.
    """

    @classmethod
    def parse_events(
        cls, 
        raw_events: List[Dict[str, Any]], 
        internal_domain: str = "example.com"
    ) -> List[Meeting]:
        """
        Parse raw Microsoft Graph events into Meeting models.

        Args:
            raw_events: List of event dictionaries from Graph API.
            internal_domain: Configurable internal domain to detect external attendees.

        Returns:
            List[Meeting]: Parsed meeting models.
        """
        meetings = []
        for event in raw_events:
            try:
                meeting = cls._map_event(event, internal_domain)
                meetings.append(meeting)
            except Exception as e:
                # Malformed events are skipped so processing continues
                print(f"Failed to parse event {event.get('id', 'UNKNOWN')}: {e}")
                
        return meetings

    @staticmethod
    def _map_event(raw_event: Dict[str, Any], internal_domain: str) -> Meeting:
        """
        Map a single Graph API event dictionary to a Meeting model.
        """

        # Event ID
        event_id = raw_event.get("id")

        # Subject
        subject = raw_event.get("subject", "No Subject")

        # Safe Graph Objects
        organizer_data = raw_event.get("organizer") or {}
        organizer_info = organizer_data.get("emailAddress", {})

        location_data = raw_event.get("location") or {}
        online_meeting_data = raw_event.get("onlineMeeting") or {}
        recurrence_data = raw_event.get("recurrence") or {}
        response_status_data = raw_event.get("responseStatus") or {}

        # Organizer
        organizer = organizer_info.get("address", "")
        organizer_name = organizer_info.get("name")

        # Attendees
        attendees = []
        external_attendees = []

        raw_attendees = raw_event.get("attendees", [])

        effective_domain = internal_domain.lower() if internal_domain else ""

        if not effective_domain and organizer and "@" in organizer:
            effective_domain = organizer.split("@")[-1].lower()

        for attendee in raw_attendees:

            email = attendee.get("emailAddress", {}).get("address", "")

            if email:

                attendees.append(email)

                if effective_domain and "@" in email:

                    attendee_domain = email.split("@")[-1].lower()

                    if attendee_domain != effective_domain:
                        external_attendees.append(email)

        # Start / End Time
        start_str = raw_event.get("start", {}).get("dateTime")
        end_str = raw_event.get("end", {}).get("dateTime")

        if not start_str or not end_str:
            raise ValueError(
                "Event is missing start or end time"
            )

        start_time = parse_graph_datetime(start_str)
        end_time = parse_graph_datetime(end_str)

        # Location
        location = location_data.get("displayName")

        # Online Meeting
        is_online = raw_event.get("isOnlineMeeting", False)

        meeting_link = None

        if is_online:
            meeting_link = raw_event.get("onlineMeetingUrl") or online_meeting_data.get("joinUrl")

        # Content
        body_preview = raw_event.get("bodyPreview")
        importance = raw_event.get("importance", "normal").title()

        # Meeting Classification

        subject_upper = subject.upper()

        meeting_type = "INTERNAL"

        if "BOARD" in subject_upper:
            meeting_type = "BOARD"

        elif "LEADERSHIP" in subject_upper:
            meeting_type = "LEADERSHIP"

        elif "CUSTOMER" in subject_upper:
            meeting_type = "CUSTOMER"

        elif "CLIENT" in subject_upper:
            meeting_type = "CUSTOMER"

        elif "VENDOR" in subject_upper:
            meeting_type = "VENDOR"

        elif "SUPPLIER" in subject_upper:
            meeting_type = "VENDOR"

        requires_ceo = (
            meeting_type in [
                "BOARD",
                "LEADERSHIP",
            ]
        )

        is_protected = (
            "CEO" in subject_upper
            or "STRATEGIC" in subject_upper
            or "PROTECTED" in subject_upper
        )

        # Recurrence
        event_type = raw_event.get("type", "singleInstance")

        is_recurring = event_type in [
            "seriesMaster",
            "occurrence",
            "exception"
        ]

        recurrence_pattern = recurrence_data.get("pattern", {}).get("type")

        # Response Status
        raw_status = response_status_data.get("response", "none").lower()

        response_status = "Pending"

        if raw_status == "accepted":
            response_status = "Accepted"

        elif raw_status == "tentativelyaccepted":
            response_status = "Tentative"

        elif raw_status == "declined":
            response_status = "Declined"

        elif raw_status in [
            "notresponded",
            "none"
        ]:
            response_status = "Pending"

        elif raw_status == "organizer":
            response_status = "Accepted"

        status = response_status

        # Event Status
        event_status = "Confirmed"

        if raw_event.get("isCancelled"):
            event_status = "Cancelled"

        elif raw_event.get("isDraft"):
            event_status = "Draft"

        timezone = raw_event.get(
            "originalStartTimeZone",
            raw_event.get("start", {}).get("timeZone", "UTC")
        )

        event_web_link = raw_event.get(
            "webLink"
        )

        return Meeting(
            event_id=event_id,
            subject=subject,
            organizer=organizer,
            organizer_name=organizer_name,
            attendees=attendees,
            external_attendees=external_attendees,
            start_time=start_time,
            end_time=end_time,
            location=location,
            meeting_link=meeting_link,
            body_preview=body_preview,

            meeting_type=meeting_type,
            requires_ceo=requires_ceo,
            is_protected=is_protected,

            importance=importance,
            is_recurring=is_recurring,
            recurrence_pattern=recurrence_pattern,
            status=status,
            response_status=response_status,
            event_status=event_status,
            timezone=timezone,
            event_web_link=event_web_link,
            meeting_url=meeting_link,
            source_system="Microsoft Graph",
        )