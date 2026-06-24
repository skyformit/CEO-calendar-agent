"""
Priority Service Tests.
"""

import json
from datetime import datetime
from pathlib import Path

from src.models.meetings import Meeting
from src.services.priority_services import (
    PriorityService,
)


def build_meeting(
    event_id: str,
    subject: str,
    meeting_type: str,
    requires_ceo: bool = False,
    is_protected: bool = False,
    is_recurring: bool = False,
    external_attendees: list[str] | None = None,
    has_conflict: bool = False,
) -> Meeting:

    return Meeting(
        event_id=event_id,
        subject=subject,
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
        is_recurring=is_recurring,
        external_attendees=(
            external_attendees
            if external_attendees is not None
            else []
        ),
        has_conflict=has_conflict,
    )


def test_priority_service() -> None:

    txt_file = (
        Path(__file__).parent
        / "priority_service_test_cases.txt"
    )

    print("\n" + "=" * 80)
    print("PRIORITY SERVICE TEST CASES")
    print("=" * 80)

    print(
        txt_file.read_text(
            encoding="utf-8"
        )
    )

    json_file = (
        Path(__file__).parent
        / "mock_priority_service.json"
    )

    with open(
        json_file,
        encoding="utf-8"
    ) as file:

        scenarios = json.load(file)

    print("\n" + "=" * 80)
    print("EXECUTING TESTS")
    print("=" * 80)

    for scenario in scenarios:

        print(
            f"\n[{scenario['test_case']}] "
            f"{scenario['description']}"
        )

        meeting = build_meeting(
            event_id="EVT001",
            subject="Test Meeting",
            meeting_type=scenario[
                "meeting_type"
            ],
            requires_ceo=scenario.get(
                "requires_ceo",
                False,
            ),
            is_protected=scenario.get(
                "is_protected",
                False,
            ),
            is_recurring=scenario.get(
                "is_recurring",
                False,
            ),
            external_attendees=scenario.get(
                "external_attendees",
                [],
            ),
            has_conflict=scenario.get(
                "has_conflict",
                False,
            ),
        )

        result = (
            PriorityService
            .calculate_priority(
                meeting
            )
        )

        print(
            f"Score: "
            f"{result.score}"
        )

        print(
            f"Priority: "
            f"{result.priority_level}"
        )

        print(
            f"Action: "
            f"{result.recommended_action}"
        )

        assert (
            result.score
            >= 0
        )

        assert (
            result.score
            <= 100
        )

        assert (
            result.priority_level
            is not None
        )

        assert (
            result.recommended_action
            is not None
        )

        print(
            "PASS"
        )