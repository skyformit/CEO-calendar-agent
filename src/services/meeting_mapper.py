from datetime import datetime

from src.models.meetings import Meeting


class MeetingMapper:
    """
    Maps Graph API events
    into Meeting models.
    """

    PROTECTED_TYPES = {
        "BOARD",
        "LEADERSHIP",
    }

    PROTECTED_KEYWORDS = [
        "board",
        "leadership",
        "executive committee",
        "steering committee",
        "investor",
        "strategy review",
        "quarterly review",
    ]

    @classmethod
    def from_graph_event(
        cls,
        event: dict,
    ) -> Meeting:
        
        organizer = (
            event.get(
                "organizer",
                {},
            )
            .get(
                "emailAddress",
                {},
            )
        )

        attendees = []
        external_attendees = []

        for attendee in event.get(
            "attendees",
            [],
        ):

            email = (
                attendee.get(
                    "emailAddress",
                    {},
                )
                .get(
                    "address",
                    "",
                )
            )

            if not email:
                continue

            attendees.append(email)

            if (
                "@ecead.ae"
                not in email.lower()
            ):
                external_attendees.append(
                    email
                )

        timezone = (
            event.get(
                "start",
                {},
            ).get(
                "timeZone",
                "UTC",
            )
        )

        start_time = cls._parse_datetime(
            event.get(
                "start",
                {},
            ).get(
                "dateTime",
                "",
            )
        )

        end_time = cls._parse_datetime(
            event.get(
                "end",
                {},
            ).get(
                "dateTime",
                "",
            )
        )

        subject = event.get(
            "subject",
            "",
        )

        meeting_type = (
            cls._classify_meeting(
                subject
            )
        )

        subject_lower = (
            subject.lower()
        )

        is_protected = (
            meeting_type
            in cls.PROTECTED_TYPES
            or any(
                keyword
                in subject_lower
                for keyword
                in cls.PROTECTED_KEYWORDS
            )
        )

        print("=" * 80)
        print(
            "GRAPH START:",
            event.get("start")
        )
        print(
            "GRAPH END:",
            event.get("end")
        )
        print(
            "TIMEZONE:",
            timezone
        )
        print(
            "START TIME:",
            start_time
        )
        print(
            "END TIME:",
            end_time
        )
        print(
            "MEETING TYPE:",
            meeting_type
        )
        print(
            "IS PROTECTED:",
            is_protected
        )
        print(
            "ATTENDEES:",
            attendees
        )
        print(
            "EXTERNAL ATTENDEES:",
            external_attendees,
        )
        print("RECURRENCE:", event.get("recurrence"))
        return Meeting(

            event_id=event.get(
                "id"
            ),

            subject=event.get(
                "subject",
                "Untitled Meeting",
            ),

            organizer=organizer.get(
                "address",
                "",
            ),

            organizer_name=organizer.get(
                "name",
                "",
            ),

            attendees=attendees,

            external_attendees=(
                external_attendees
            ),

            start_time=start_time,

            end_time=end_time,

            location=(
                event.get(
                    "location",
                    {},
                ).get(
                    "displayName",
                    "",
                )
            ),

            meeting_type=meeting_type,

            is_protected=is_protected,

            meeting_link=(
                cls._extract_meeting_url(
                    event
                )
            ),

            body_preview=event.get(
                "bodyPreview",
                "",
            ),

            importance=event.get(
                "importance",
                "normal",
            ),
            

            is_recurring=(
                event.get("recurrence") is not None
                or event.get("seriesMasterId") is not None
                or event.get("type") in [
                    "occurrence",
                    "exception",
                    "seriesMaster",
                ]
            ),

            recurrence_pattern=(
                event.get("recurrence", {})
                .get("pattern", {})
                .get("type")
                if event.get("recurrence")
                else (
                    "Recurring Series Occurrence"
                    if event.get("type") == "occurrence"
                    else None
                )
            ),
            requires_ceo=(
                cls._requires_ceo(
                    event
                )
            ),

            status="Pending",

            response_status="Pending",

            event_status="Confirmed",

            timezone=timezone,

            event_web_link=event.get(
                "webLink"
            ),

            meeting_url=(
                cls._extract_meeting_url(
                    event
                )
            ),

            source_system="Microsoft Graph",
        )

    @staticmethod
    def _parse_datetime(
        value: str,
    ) -> datetime:
        """
        Parse Graph datetime exactly
        as returned by Graph.
        """

        if not value:
            return datetime.utcnow()

        try:

            return datetime.fromisoformat(
                value
            )

        except Exception:

            return datetime.utcnow()

    @staticmethod
    def _classify_meeting(
        subject: str,
    ) -> str:

        subject = subject.lower()

        if "board" in subject:
            return "BOARD"

        if (
            "leadership" in subject
            or
            "executive" in subject
        ):
            return "LEADERSHIP"

        if (
            "customer" in subject
            or
            "client" in subject
        ):
            return "CUSTOMER"

        if (
            "vendor" in subject
            or
            "supplier" in subject
        ):
            return "VENDOR"

        return "INTERNAL"

    @staticmethod
    def _requires_ceo(
        event: dict,
    ) -> bool:

        subject = (
            event.get(
                "subject",
                "",
            )
            .lower()
        )

        keywords = [
            "board",
            "leadership",
            "executive",
            "strategy",
            "steering committee",
            "investor",
        ]

        return any(
            keyword in subject
            for keyword in keywords
        )

    @staticmethod
    def _extract_meeting_url(
        event: dict,
    ) -> str | None:

        online_meeting = (
            event.get(
                "onlineMeeting"
            )
            or {}
        )

        return (
            online_meeting.get(
                "joinUrl"
            )
        )