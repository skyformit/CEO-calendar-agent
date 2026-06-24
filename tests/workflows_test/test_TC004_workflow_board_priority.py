"""
TC004 - Protected Board Meeting Workflow Test.

Objective:
Validate highest-priority executive
meeting behavior.

Expected Outcome:

Board Strategy Session
    -> Accept

Priority Score = 100
Priority Level = Critical

No Conflicts
"""

from src.providers.calendar_provider import (
    CalendarProvider,
)

from src.workflows.ceo_calendar_workflow import (
    CEOCalendarWorkflow,
)


class BoardPriorityProvider(
    CalendarProvider
):

    def get_today_events(
        self,
    ):

        return [
            {
                "id": "EVT001",
                "subject":
                    "Board Strategy Session",
                "organizer":
                    "board@company.com",
                "start":
                    "2026-06-15T09:00:00",
                "end":
                    "2026-06-15T10:00:00",
                "meeting_type":
                    "BOARD",
                "requires_ceo":
                    True,
                "is_protected":
                    True,
            }
        ]


def test_workflow_board_priority():

    # =====================================
    # Provider
    # =====================================

    provider = (
        BoardPriorityProvider()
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
        meeting.meeting_type
        == "BOARD"
    )

    assert (
        meeting.requires_ceo
        is True
    )

    assert (
        meeting.is_protected
        is True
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
        == 100
    )

    assert (
        priority.priority_level
        == "Critical"
    )

    # =====================================
    # Response Validation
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

    # =====================================
    # Console Output
    # =====================================

    print(
        "\n[PASS] TC004 Validation Complete"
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