from datetime import datetime
from datetime import timedelta
from datetime import timezone

from src.models.meetings import Meeting
from src.services.conflict_services import ConflictService


def test_ceo_mandatory_conflict():

    ceo_meeting = Meeting(
        event_id="CEO-001",
        subject="Board Review",
        organizer="chairman@ecead.ae",
        start_time=datetime.now(timezone.utc),
        end_time=datetime.now(timezone.utc) + timedelta(hours=2),
        meeting_type="BOARD",
        requires_ceo=True,
    )

    incoming_meeting = Meeting(
        event_id="INT-001",
        subject="Internal Sync",
        organizer="manager@ecead.ae",
        start_time=datetime.now(timezone.utc) + timedelta(minutes=30),
        end_time=datetime.now(timezone.utc) + timedelta(hours=1),
        meeting_type="INTERNAL",
    )

    result = ConflictService.has_ceo_mandatory_conflict(
        incoming_meeting,
        [ceo_meeting]
    )

    print("\n" + "=" * 80)
    print("CEO MANDATORY CONFLICT TEST")
    print("=" * 80)

    print(f"CEO Mandatory Conflict: {result}")

    assert result is True