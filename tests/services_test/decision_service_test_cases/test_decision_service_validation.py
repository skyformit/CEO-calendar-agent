"""
Decision Service Validation Tests.
"""

from datetime import datetime

from src.models.conflict_result import (
    ConflictResult,
)

from src.models.meetings import (
    Meeting,
)

from src.models.priority_score import (
    PriorityScore,
)

from src.services.decision_services import (
    DecisionService,
)


def build_objects():

    meeting = Meeting(
        event_id="EVT001",
        subject="Test Meeting",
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
        meeting_type="BOARD",
        external_attendees=[],
    )

    priority = PriorityScore(
        meeting_id="EVT001",
        score=90,
        priority_level="Critical",
        scoring_factors=[],
        decision_reason="Test Decision",
    )

    conflict = ConflictResult(
        has_conflict=False,
        primary_meeting_id="EVT001",
        conflicting_meeting_id="EVT002",
        overlap_minutes=0,
        conflict_reason="None",
    )

    return (
        meeting,
        priority,
        conflict,
    )


def test_response_created():

    (
        meeting,
        priority,
        conflict,
    ) = build_objects()

    result = DecisionService.evaluate(
        meeting=meeting,
        priority_score=priority,
        conflict_result=conflict,
        invitation_id="INV001",
    )

    assert result is not None


def test_response_id_generated():

    (
        meeting,
        priority,
        conflict,
    ) = build_objects()

    result = DecisionService.evaluate(
        meeting=meeting,
        priority_score=priority,
        conflict_result=conflict,
        invitation_id="INV001",
    )

    assert result.response_id is not None
    assert len(result.response_id) > 0


def test_invitation_id_populated():

    (
        meeting,
        priority,
        conflict,
    ) = build_objects()

    result = DecisionService.evaluate(
        meeting=meeting,
        priority_score=priority,
        conflict_result=conflict,
        invitation_id="INV001",
    )

    assert result.invitation_id == "INV001"


def test_meeting_id_populated():

    (
        meeting,
        priority,
        conflict,
    ) = build_objects()

    result = DecisionService.evaluate(
        meeting=meeting,
        priority_score=priority,
        conflict_result=conflict,
        invitation_id="INV001",
    )

    assert result.meeting_id == "EVT001"


def test_action_exists():

    (
        meeting,
        priority,
        conflict,
    ) = build_objects()

    result = DecisionService.evaluate(
        meeting=meeting,
        priority_score=priority,
        conflict_result=conflict,
        invitation_id="INV001",
    )

    assert result.action in [
        "Accept",
        "Tentative",
        "Decline",
        "Review",
    ]


def test_decision_reason_exists():

    (
        meeting,
        priority,
        conflict,
    ) = build_objects()

    result = DecisionService.evaluate(
        meeting=meeting,
        priority_score=priority,
        conflict_result=conflict,
        invitation_id="INV001",
    )

    assert result.decision_reason is not None
    assert len(result.decision_reason) > 0


def test_confidence_score_valid():

    (
        meeting,
        priority,
        conflict,
    ) = build_objects()

    result = DecisionService.evaluate(
        meeting=meeting,
        priority_score=priority,
        conflict_result=conflict,
        invitation_id="INV001",
    )

    assert (
        0.0
        <= result.confidence_score
        <= 1.0
    )


def test_status_default():

    (
        meeting,
        priority,
        conflict,
    ) = build_objects()

    result = DecisionService.evaluate(
        meeting=meeting,
        priority_score=priority,
        conflict_result=conflict,
        invitation_id="INV001",
    )

    assert result.status == "Pending"


def test_generated_by():

    (
        meeting,
        priority,
        conflict,
    ) = build_objects()

    result = DecisionService.evaluate(
        meeting=meeting,
        priority_score=priority,
        conflict_result=conflict,
        invitation_id="INV001",
    )

    assert (
        result.generated_by
        == "DecisionService"
    )


def test_created_at_exists():

    (
        meeting,
        priority,
        conflict,
    ) = build_objects()

    result = DecisionService.evaluate(
        meeting=meeting,
        priority_score=priority,
        conflict_result=conflict,
        invitation_id="INV001",
    )

    assert result.created_at is not None


def test_manual_review_accept():

    (
        meeting,
        priority,
        conflict,
    ) = build_objects()

    meeting.meeting_type = "INTERNAL"

    result = DecisionService.evaluate(
        meeting=meeting,
        priority_score=priority,
        conflict_result=conflict,
        invitation_id="INV001",
    )

    assert (
        DecisionService.requires_manual_review(
            result
        )
        is False
    )


def test_manual_review_review():

    (
        meeting,
        priority,
        conflict,
    ) = build_objects()

    meeting.meeting_type = "INTERNAL"

    conflict.has_conflict = True
    priority.score = 95

    result = DecisionService.evaluate(
        meeting=meeting,
        priority_score=priority,
        conflict_result=conflict,
        invitation_id="INV001",
    )

    assert (
        result.action
        == "Review"
    )

    assert (
        DecisionService.requires_manual_review(
            result
        )
        is True
    )