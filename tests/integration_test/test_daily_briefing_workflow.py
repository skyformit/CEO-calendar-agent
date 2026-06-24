from datetime import datetime
from datetime import timedelta
from datetime import timezone

from src.models.meetings import Meeting

from src.services.priority_services import PriorityService
from src.services.conflict_services import ConflictService
from src.services.decision_services import DecisionService
from src.services.briefing_services import BriefingService


def test_daily_briefing_workflow():

    print("\n" + "=" * 80)
    print("CEO DAILY BRIEFING WORKFLOW TEST")
    print("=" * 80)

    # ==========================================================
    # Step 1 - Create Sample Meetings
    # ==========================================================

    meetings = [

        Meeting(
            event_id="BOARD-001",
            subject="Board of Directors Meeting",
            organizer="chairman@ecead.ae",
            start_time=datetime.now(timezone.utc),
            end_time=datetime.now(timezone.utc) + timedelta(hours=2),
            meeting_type="BOARD",
            requires_ceo=True,
        ),

        Meeting(
            event_id="CUSTOMER-001",
            subject="Customer Escalation Review",
            organizer="sales@ecead.ae",
            start_time=datetime.now(timezone.utc) + timedelta(minutes=30),
            end_time=datetime.now(timezone.utc) + timedelta(hours=1, minutes=30),
            meeting_type="CUSTOMER",
            external_attendees=[
                "ceo@client.com"
            ],
        ),

        Meeting(
            event_id="INTERNAL-001",
            subject="Weekly Team Sync",
            organizer="manager@ecead.ae",
            start_time=datetime.now(timezone.utc) + timedelta(hours=3),
            end_time=datetime.now(timezone.utc) + timedelta(hours=4),
            meeting_type="INTERNAL",
        ),
    ]

    print(f"\nMeetings Loaded: {len(meetings)}")

    # ==========================================================
    # Step 2 - Priority Scoring
    # ==========================================================

    priority_service = PriorityService()

    priority_scores = []

    for meeting in meetings:

        score = priority_service.calculate_priority(
            meeting
        )

        priority_scores.append(score)

    print(
        f"Priority Scores Generated: "
        f"{len(priority_scores)}"
    )

    # ==========================================================
    # Step 3 - Conflict Detection
    # ==========================================================

    conflict_service = ConflictService()

    conflicts = conflict_service.detect_all_conflicts(
        meetings
    )

    print(
        f"Conflicts Found: "
        f"{len(conflicts)}"
    )

    # ==========================================================
    # Step 4 - Decision Engine
    # ==========================================================

    responses = []

    for meeting, priority_score in zip(
        meetings,
        priority_scores,
    ):

        meeting_conflict = next(
            (
                conflict
                for conflict in conflicts
                if conflict.primary_meeting_id
                == meeting.event_id
            ),
            None,
        )

        response = DecisionService.evaluate(
            meeting=meeting,
            priority_score=priority_score,
            conflict_result=meeting_conflict,
        )

        responses.append(response)

    print(
        f"Responses Generated: "
        f"{len(responses)}"
    )

    # ==========================================================
    # Step 5 - Generate Briefing
    # ==========================================================

    briefing = BriefingService.generate_briefing(
        meetings=meetings,
        responses=responses,
        conflicts=conflicts,
    )

    # ==========================================================
    # Output
    # ==========================================================

    print("\n" + "=" * 80)
    print("CEO DAILY BRIEFING")
    print("=" * 80)

    print(
        f"Total Meetings: "
        f"{briefing.total_meetings}"
    )

    print(
        f"Conflict Count: "
        f"{briefing.conflict_count}"
    )

    print("\nSummary:")

    print(
        briefing.summary
    )

    print("\nRecommendations:")

    for recommendation in briefing.recommendations:

        print(
            f" - {recommendation}"
        )

    # ==========================================================
    # Assertions
    # ==========================================================

    assert briefing.total_meetings == 3

    assert len(responses) == 3

    assert briefing.summary is not None

    assert len(
        briefing.recommendations
    ) > 0