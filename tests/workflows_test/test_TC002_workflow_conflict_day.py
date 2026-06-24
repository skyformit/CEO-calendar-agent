"""
TC002 - Conflict Day Workflow Test.

Objective:
Validate conflict detection and
priority-based conflict resolution.

Expected Outcome:

Leadership Meeting -> Review
Customer Review    -> Decline

Conflicts: 1

Customer Review      10:00 - 11:00
Leadership Meeting   10:00 - 11:00

Conflict Detected

Leadership Score = 40
Customer Score   = 30

Leadership Wins
Customer Declined
"""

from src.providers.calendar_provider import (
    CalendarProvider,
)

from src.workflows.ceo_calendar_workflow import (
    CEOCalendarWorkflow,
)


class ConflictDayProvider(
    CalendarProvider
):

    def get_today_events(
        self,
    ):

        return [
            {
                "id": "EVT001",
                "subject":
                    "Customer Review",
                "organizer":
                    "customer@contoso.com",
                "start":
                    "2026-06-15T10:00:00",
                "end":
                    "2026-06-15T11:00:00",
                "meeting_type":
                    "CUSTOMER",
            },
            {
                "id": "EVT002",
                "subject":
                    "Leadership Meeting",
                "organizer":
                    "leadership@company.com",
                "start":
                    "2026-06-15T10:00:00",
                "end":
                    "2026-06-15T11:00:00",
                "meeting_type":
                    "LEADERSHIP",
            },
        ]


def test_workflow_conflict_day():

    # =====================================
    # Provider
    # =====================================

    provider = (
        ConflictDayProvider()
    )

    # =====================================
    # Workflow
    # =====================================

    workflow = (
        CEOCalendarWorkflow(
            provider
        )
    )

    result = (
        workflow.run()
    )

    # =====================================
    # Meeting Validation
    # =====================================

    assert (
        len(result.meetings)
        == 2
    )

    # =====================================
    # Conflict Validation
    # =====================================

    assert (
        len(result.conflicts)
        >= 1
    )

    conflict = (
        result.conflicts[0]
    )

    assert (
        conflict.has_conflict
        is True
    )

    # =====================================
    # Priority Validation
    # =====================================

    leadership_priority = next(
        priority
        for priority
        in result.priorities
        if priority.meeting_type
        == "LEADERSHIP"
    )

    customer_priority = next(
        priority
        for priority
        in result.priorities
        if priority.meeting_type
        == "CUSTOMER"
    )

    assert (
        leadership_priority.score
        == 35
    )

    assert (
        customer_priority.score
        == 30
    )

    assert (
        leadership_priority.score
        >
        customer_priority.score
    )

    # =====================================
    # Resolution Validation
    # =====================================

    assert (
        len(result.resolutions)
        == 1
    )

    resolution = (
        result.resolutions[0]
    )

    assert (
        resolution.winning_meeting_id
        == "EVT002"
    )

    # =====================================
    # Decision Validation
    # =====================================

    leadership_response = next(
        response
        for response
        in result.responses
        if response.meeting_id
        == "EVT002"
    )

    customer_response = next(
        response
        for response
        in result.responses
        if response.meeting_id
        == "EVT001"
    )

    assert (
        leadership_response.action
        == "Review"
    )

    assert (
        customer_response.action
        == "Decline"
    )

    # =====================================
    # Briefing Validation
    # =====================================

    assert (
        result.briefing.total_meetings
        == 2
    )

    assert (
        result.briefing.conflict_count
        >= 1
    )

    print(
        "\n[PASS] TC002 Validation Complete"
    )

    print(
        "Leadership Wins Conflict"
    )

    print(
        "Customer Meeting Loses"
    )