"""
Conflict Service Test

Scenario:
Multiple meetings with overlaps.

Expected:
- detect_all_conflicts() returns conflicts
- calculate_conflict_count() returns correct count
"""

from datetime import datetime
from datetime import timedelta
from datetime import timezone

from src.models.meetings import Meeting
from src.services.conflict_services import ConflictService


def test_detect_all_conflicts():

    now = datetime.now(timezone.utc)

    meeting_1 = Meeting(
        event_id="M1",
        subject="Board Meeting",
        organizer="chairman@ecead.ae",
        start_time=now,
        end_time=now + timedelta(hours=1),
        meeting_type="BOARD",
    )

    meeting_2 = Meeting(
        event_id="M2",
        subject="Customer Meeting",
        organizer="sales@ecead.ae",
        start_time=now + timedelta(minutes=30),
        end_time=now + timedelta(hours=2),
        meeting_type="CUSTOMER",
    )

    meeting_3 = Meeting(
        event_id="M3",
        subject="Internal Sync",
        organizer="manager@ecead.ae",
        start_time=now + timedelta(hours=3),
        end_time=now + timedelta(hours=4),
        meeting_type="INTERNAL",
    )

    meetings = [
        meeting_1,
        meeting_2,
        meeting_3,
    ]

    conflicts = ConflictService.detect_all_conflicts(
        meetings
    )

    conflict_count = (
        ConflictService.calculate_conflict_count(
            meetings
        )
    )

    print("\n" + "=" * 80)
    print("DETECT ALL CONFLICTS TEST")
    print("=" * 80)

    print(
        f"Total Meetings: "
        f"{len(meetings)}"
    )

    print(
        f"Conflicts Found: "
        f"{len(conflicts)}"
    )

    print(
        f"Conflict Count: "
        f"{conflict_count}"
    )

    for idx, conflict in enumerate(
        conflicts,
        start=1,
    ):

        print(
            f"\nConflict #{idx}"
        )

        print(
            f"Primary: "
            f"{conflict.primary_meeting_id}"
        )

        print(
            f"Conflicting: "
            f"{conflict.conflicting_meeting_id}"
        )

        print(
            f"Overlap Minutes: "
            f"{conflict.overlap_minutes}"
        )

        print(
            f"Reason: "
            f"{conflict.conflict_reason}"
        )

    assert len(conflicts) > 0

    assert conflict_count > 0

    assert any(
        conflict.has_conflict
        for conflict in conflicts
    )