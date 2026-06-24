"""
Decision Service Tests.
"""

import json
from datetime import datetime
from pathlib import Path

from src.models.conflict_result import (
    ConflictResult,
)
from src.models.meetings import Meeting
from src.models.priority_score import (
    PriorityScore,
)
from src.services.decision_services import (
    DecisionService,
)


def build_meeting(
    requires_ceo: bool = False,
    is_protected: bool = False,
    meeting_type: str = "INTERNAL",
) -> Meeting:

    return Meeting(
        event_id="EVT001",
        subject="Board Review",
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
        requires_ceo=requires_ceo,
        is_protected=is_protected,
        external_attendees=[],
    )

def build_priority(
    score: int,
) -> PriorityScore:

    if score >= 90:
        level = "Critical"

    elif score >= 75:
        level = "High"

    elif score >= 50:
        level = "Medium"

    else:
        level = "Low"

    return PriorityScore(
        meeting_id="EVT001",
        score=score,
        priority_level=level,
        scoring_factors=[],
        decision_reason="Test",
    )


def build_conflict(
    has_conflict: bool,
) -> ConflictResult:

    return ConflictResult(
        has_conflict=has_conflict,
        primary_meeting_id="EVT001",
        conflicting_meeting_id="EVT002",
        overlap_minutes=30,
        conflict_reason="Overlap",
    )


def test_decision_service():

    json_file = (
        Path(__file__).parent
        / "mock_decision_service.json"
    )

    with open(
        json_file,
        encoding="utf-8",
    ) as file:

        scenarios = json.load(file)

    for scenario in scenarios:

        print(
            "\nSCENARIO:",
            scenario,
        )

        assert (
            "score" in scenario
        ), (
            f"Missing score field: "
            f"{scenario}"
        )

        assert (
            "expected" in scenario
        ), (
            f"Missing expected field: "
            f"{scenario}"
        )

        meeting = build_meeting(
            requires_ceo=scenario.get(
                "requires_ceo",
                False,
            ),
            is_protected=scenario.get(
                "is_protected",
                False,
            ),
        )

        priority = build_priority(
            scenario[
                "score"
            ]
        )

        conflict = build_conflict(
            scenario.get(
                "has_conflict",
                False,
            )
        )

        result = (
            DecisionService
            .evaluate(
                meeting=meeting,
                priority_score=priority,
                conflict_result=conflict,
                invitation_id="INV001",
            )
        )

        print(
            f"Expected: "
            f"{scenario['expected']}"
        )

        print(
            f"Actual: "
            f"{result.action}"
        )

        assert (
            result.action
            == scenario[
                "expected"
            ]
        )
