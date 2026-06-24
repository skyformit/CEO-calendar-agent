"""
TC005 - CEO Mandatory Meeting Workflow Test.

Objective:
Validate CEO-required meeting
prioritization and acceptance.

Expected Outcome:

Leadership Strategy Meeting
    -> Accept

Priority Score = 75
Priority Level = High

No Conflicts
"""

from src.providers.calendar_provider import (
    CalendarProvider,
)

from src.workflows.ceo_calendar_workflow import (
    CEOCalendarWorkflow,
)


class CEOMandatoryProvider(
    CalendarProvider
):

    def get_today_events(
        self,
    ):

        return [
            {
                "id": "EVT001",
                "subject":
                    "Leadership Strategy Meeting",
                "organizer":
                    "leadership@company.com",
                "start":
                    "2026-06-15T09:00:00",
                "end":
                    "2026-06-15T10:00:00",
                "meeting_type":
                    "LEADERSHIP",
                "requires_ceo":
                    True,
                "is_protected":
                    False,
            }
        ]


def test_workflow_ceo_mandatory():

    # =====================================
    # Provider
    # =====================================

    provider = (
        CEOMandatoryProvider()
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
        == 1
    )

    meeting = (
        result.meetings[0]
    )

    assert (
        meeting.requires_ceo
        is True
    )

    assert (
        meeting.is_protected
        is False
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

    priority = (
        result.priorities[0]
    )

    assert (
        priority.score
        == 90
    )

    assert (
        priority.priority_level
        == "Critical"
    )

    # =====================================
    # Decision Validation
    # =====================================

    response = (
        result.responses[0]
    )

    assert (
        response.action
        == "Accept"
    )

    # =====================================
    # Briefing Validation
    # =====================================

    assert (
        result.briefing.total_meetings
        == 1
    )

    assert (
        result.briefing.conflict_count
        == 0
    )

    assert (
        "Accepted: 1"
        in result.briefing.summary
    )

    print(
        "\n[PASS] TC005 Validation Complete"
    )

    print(
        f"Priority Score : "
        f"{priority.score}"
    )

    print(
        f"Priority Level : "
        f"{priority.priority_level}"
    )

    print(
        f"Decision       : "
        f"{response.action}"
    )