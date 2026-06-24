"""
Priority Service Validation Tests.
"""

from datetime import datetime

from src.models.meetings import Meeting
from src.services.priority_services import (
    PriorityService,
)


def build_meeting(
    meeting_type: str,
):

    return Meeting(
        event_id="EVT001",
        subject="Test",
        organizer="ceo@company.com",
        start_time=datetime(
            2026,
            6,
            15,
            10,
            0,
        ),
        end_time=datetime(
            2026,
            6,
            15,
            11,
            0,
        ),
        meeting_type=meeting_type,
        external_attendees=[],
    )


def test_score_never_above_100():

    meeting = build_meeting(
        "BOARD"
    )

    meeting.requires_ceo = True
    meeting.is_protected = True
    meeting.is_recurring = True

    # MUST be a list
    meeting.external_attendees = [
        "customer@company.com"
    ]

    result = (
        PriorityService
        .calculate_priority(
            meeting
        )
    )

    assert result.score <= 100


def test_score_never_below_0():

    meeting = build_meeting(
        "UNKNOWN"
    )

    meeting.has_conflict = True

    result = (
        PriorityService
        .calculate_priority(
            meeting
        )
    )

    assert result.score >= 0


def test_priority_level_exists():

    meeting = build_meeting(
        "BOARD"
    )

    result = (
        PriorityService
        .calculate_priority(
            meeting
        )
    )

    assert (
        result.priority_level
        in [
            "Low",
            "Medium",
            "High",
            "Critical",
        ]
    )


def test_recommended_action_exists():

    meeting = build_meeting(
        "BOARD"
    )

    result = (
        PriorityService
        .calculate_priority(
            meeting
        )
    )

    assert (
        result.recommended_action
        in [
            "Accept",
            "Tentative",
            "Decline",
        ]
    )