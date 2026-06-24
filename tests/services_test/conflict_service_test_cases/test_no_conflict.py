from datetime import datetime
from datetime import timedelta
from datetime import timezone

from src.models.meetings import Meeting
from src.services.conflict_services import ConflictService


def test_no_conflict():

    meeting_1 = Meeting(
        event_id="BOARD-001",
        subject="Board Meeting",
        organizer="chairman@ecead.ae",
        start_time=datetime.now(timezone.utc),
        end_time=datetime.now(timezone.utc) + timedelta(hours=1),
        meeting_type="BOARD",
    )

    meeting_2 = Meeting(
        event_id="INT-001",
        subject="Internal Team Sync",
        organizer="manager@ecead.ae",
        start_time=datetime.now(timezone.utc) + timedelta(hours=2),
        end_time=datetime.now(timezone.utc) + timedelta(hours=3),
        meeting_type="INTERNAL",
    )

    result = ConflictService.detect_conflict(
        meeting_1,
        [meeting_2]
    )

    print("\n" + "=" * 80)
    print("NO CONFLICT TEST")
    print("=" * 80)

    print(f"Conflict: {result.has_conflict}")
    print(f"Primary Meeting: {result.primary_meeting_id}")

    assert result.has_conflict is False
    assert result.primary_meeting_id == "BOARD-001"