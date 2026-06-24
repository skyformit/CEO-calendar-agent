# tests/mock_data/e2e_external.py

EXTERNAL_ATTENDEE_EVENTS = [
    {
        "id": "evt-401",
        "subject": "Customer Partnership Review",
        "organizer": "sales@company.com",
        "start": "2026-06-20T14:00:00",
        "end": "2026-06-20T15:00:00",
        "meeting_type": "CUSTOMER",
        "external_attendees": [
            "ceo@client.com",
            "director@partner.com",
        ],
    }
]