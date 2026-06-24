from datetime import date
from datetime import datetime
from datetime import timedelta
from datetime import timezone

from src.models.meetings import Meeting
from src.models.response import Response
from src.models.conflict_result import ConflictResult

from src.services.briefing_services import BriefingService


def test_generate_briefing():

    meeting = Meeting(
        event_id="M1",
        subject="Board Meeting",
        organizer="chairman@ecead.ae",
        start_time=datetime.now(timezone.utc),
        end_time=datetime.now(timezone.utc) + timedelta(hours=1),
        meeting_type="BOARD",
    )

    response = Response(
    response_id="RESP-001",
    invitation_id="INV-001",
    meeting_id="M1",
    action="Review",
    decision_reason="Board meeting requires executive review.",
    confidence_score=0.95,
    )

    conflict = ConflictResult(
        has_conflict=True,
        primary_meeting_id="M1",
        conflicting_meeting_id="M2",
        overlap_minutes=30,
        conflict_reason="Overlap with Customer Meeting",
    )

    briefing = BriefingService.generate_briefing(
        meetings=[meeting],
        responses=[response],
        conflicts=[conflict],
        briefing_date=date.today(),
    )

    print("\n" + "=" * 80)
    print("CEO DAILY BRIEFING TEST")
    print("=" * 80)

    print(f"Date: {briefing.briefing_date}")
    print(f"Total Meetings: {briefing.total_meetings}")
    print(f"Conflict Count: {briefing.conflict_count}")

    print("\nSummary:")
    print(briefing.summary)

    print("\nRecommendations:")

    for recommendation in briefing.recommendations:
        print(f" - {recommendation}")

    assert briefing.total_meetings == 1
    assert briefing.conflict_count == 1
    assert len(briefing.recommendations) > 0