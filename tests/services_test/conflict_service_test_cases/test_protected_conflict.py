from datetime import datetime
from datetime import timedelta
from datetime import timezone

from src.models.meetings import Meeting
from src.services.conflict_services import ConflictService


def test_protected_conflict():

    protected_meeting = Meeting(
        event_id="PROTECTED-001",
        subject="CEO Strategy Session",
        organizer="ceo.office@ecead.ae",
        start_time=datetime.now(timezone.utc),
        end_time=datetime.now(timezone.utc) + timedelta(hours=2),
        meeting_type="INTERNAL",
        is_protected=True,
    )

    incoming_meeting = Meeting(
        event_id="CUSTOMER-001",
        subject="Customer Escalation",
        organizer="sales@ecead.ae",
        start_time=datetime.now(timezone.utc) + timedelta(minutes=30),
        end_time=datetime.now(timezone.utc) + timedelta(hours=1),
        meeting_type="CUSTOMER",
    )

    result = ConflictService.has_protected_conflict(
        incoming_meeting,
        [protected_meeting]
    )

    print("\n" + "=" * 80)
    print("PROTECTED CONFLICT TEST")
    print("=" * 80)

    print(f"Protected Conflict: {result}")

    assert result is True