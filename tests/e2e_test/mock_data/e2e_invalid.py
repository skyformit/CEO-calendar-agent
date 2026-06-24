# tests/mock_data/e2e_invalid.py

INVALID_EVENTS = [

    # Invalid event
    {
        "id": "bad-001",
        "subject": "Broken Event",

        # Missing:
        # organizer
        # start
        # end
        # meeting_type
    },

    # Valid event
    {
        "id": "evt-801",
        "subject": "Board Meeting",
        "organizer": "board@company.com",
        "start": "2026-06-20T09:00:00",
        "end": "2026-06-20T10:00:00",
        "meeting_type": "BOARD",
    },
]