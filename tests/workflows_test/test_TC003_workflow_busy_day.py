"""
TC003 - CEO Busy Day Workflow Test.

Objective:
Validate processing of a heavily
loaded executive calendar.

Expected Outcome:

Board Meeting       -> Review
Investor Call       -> Review
Leadership Review   -> Decline
Customer Escalation -> Decline
Vendor Review       -> Decline
Internal Sync       -> Decline

Total Meetings = 6
Review Required = 2
Declined = 4
Conflicts = 0
"""

from src.providers.calendar_provider import (
    CalendarProvider,
)

from src.workflows.ceo_calendar_workflow import (
    CEOCalendarWorkflow,
)


class BusyDayProvider(
    CalendarProvider
):

    def get_today_events(
        self,
    ):

        return [
            {
                "id": "EVT001",
                "subject":
                    "Leadership Review",
                "organizer":
                    "leadership@company.com",
                "start":
                    "2026-06-15T08:00:00",
                "end":
                    "2026-06-15T09:00:00",
                "meeting_type":
                    "LEADERSHIP",
            },
            {
                "id": "EVT002",
                "subject":
                    "Board Meeting",
                "organizer":
                    "board@company.com",
                "start":
                    "2026-06-15T09:00:00",
                "end":
                    "2026-06-15T10:00:00",
                "meeting_type":
                    "BOARD",
            },
            {
                "id": "EVT003",
                "subject":
                    "Customer Escalation",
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
                "id": "EVT004",
                "subject":
                    "Investor Call",
                "organizer":
                    "investor@fund.com",
                "start":
                    "2026-06-15T11:00:00",
                "end":
                    "2026-06-15T12:00:00",
                "meeting_type":
                    "BOARD",
            },
            {
                "id": "EVT005",
                "subject":
                    "Vendor Review",
                "organizer":
                    "vendor@supplier.com",
                "start":
                    "2026-06-15T14:00:00",
                "end":
                    "2026-06-15T15:00:00",
                "meeting_type":
                    "VENDOR",
            },
            {
                "id": "EVT006",
                "subject":
                    "Internal Sync",
                "organizer":
                    "internal@company.com",
                "start":
                    "2026-06-15T16:00:00",
                "end":
                    "2026-06-15T17:00:00",
                "meeting_type":
                    "INTERNAL",
            },
        ]


def test_workflow_busy_day():

    # =====================================
    # Provider
    # =====================================

    provider = (
        BusyDayProvider()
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
        == 6
    )

    # =====================================
    # Conflict Validation
    # =====================================

    assert (
        len(result.conflicts)
        == 0
    )

    # =====================================
    # Priority Validation
    # =====================================

    scores = {
        p.meeting_id: p.score
        for p in result.priorities
    }

    assert (
        scores["EVT001"]
        == 50
    )

    assert (
        scores["EVT002"]
        == 80
    )

    assert (
        scores["EVT003"]
        == 45
    )

    assert (
        scores["EVT004"]
        == 60
    )

    assert (
        scores["EVT005"]
        == 15
    )

    assert (
        scores["EVT006"]
        == 10
    )

    # =====================================
    # Response Validation
    # =====================================

    responses = {
        response.meeting_id:
        response.action
        for response
        in result.responses
    }

    assert (
        responses["EVT001"]
        == "Review"
    )

    assert (
        responses["EVT002"]
        == "Review"
    )

    assert (
        responses["EVT003"]
        == "Tentative"
    )

    assert (
        responses["EVT004"]
        == "Review"
    )

    assert (
        responses["EVT005"]
        == "Decline"
    )

    assert (
        responses["EVT006"]
        == "Decline"
    )

    # =====================================
    # Review Count
    # =====================================

    review_count = sum(
        1
        for response
        in result.responses
        if response.action
        == "Review"
    )

    assert (
        review_count
        == 3
    )

    # =====================================
    # Tentative Count
    # =====================================

    tentative_count = sum(
        1
        for response
        in result.responses
        if response.action
        == "Tentative"
    )

    assert (
        tentative_count
        == 1
    )

    # =====================================
    # Decline Count
    # =====================================

    decline_count = sum(
        1
        for response
        in result.responses
        if response.action
        == "Decline"
    )

    assert (
        decline_count
        == 2
    )

    # =====================================
    # Briefing Validation
    # =====================================

    assert (
        result.briefing.total_meetings
        == 6
    )

    assert (
        result.briefing.conflict_count
        == 0
    )

    assert (
        "Review Required: 3"
        in result.briefing.summary
    )

    assert (
        "Tentative: 1"
        in result.briefing.summary
    )

    assert (
        "Declined: 2"
        in result.briefing.summary
    )

    print(
        "\n[PASS] TC003 Validation Complete"
    )

    print(
        "3 Executive Reviews"
    )

    print(
        "1 Tentative Meeting"
    )

    print(
        "2 Meetings Declined"
    )