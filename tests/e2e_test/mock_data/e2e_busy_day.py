# tests/mock_data/e2e_busy_day.py

BUSY_DAY_EVENTS = [
    {
        "id": f"evt-{i}",
        "subject": f"Meeting {i}",
        "organizer": "admin@company.com",
        "start": f"2026-06-20T{8+i:02d}:00:00",
        "end": f"2026-06-20T{9+i:02d}:00:00",
        "meeting_type": (
            "BOARD"
            if i % 5 == 0
            else "LEADERSHIP"
            if i % 4 == 0
            else "CUSTOMER"
        ),
    }
    for i in range(1, 11)
]