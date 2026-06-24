from datetime import date
from datetime import datetime
from datetime import timedelta
from datetime import timezone

from src.models.meetings import Meeting
from src.models.response import Response

from src.services.briefing_services import BriefingService


def test_no_action_required_briefing():

    meeting = Meeting(
        event_id="M1",
        subject="Internal Team Sync",
        organizer="manager@ecead.ae",
        start_time=datetime.now(timezone.utc),
        end_time=datetime.now(timezone.utc) + timedelta(hours=1),
        meeting_type="INTERNAL",
    )

    response = Response(
        response_id="RESP-001",
        invitation_id="INV-001",
        meeting_id="M1",
        action="Accept",
        decision_reason="Meeting accepted.",
    )

    briefing = BriefingService.generate_briefing(
        meetings=[meeting],
        responses=[response],
        conflicts=[],
        briefing_date=date.today(),
    )

    print("\n" + "=" * 80)
    print("NO ACTION REQUIRED BRIEFING TEST")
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

    assert briefing.conflict_count == 0

    assert "No action required." in briefing.recommendations