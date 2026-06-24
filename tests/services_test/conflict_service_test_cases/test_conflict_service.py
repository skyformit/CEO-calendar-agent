"""
Conflict Service Tests.
"""

import json
from datetime import datetime
from pathlib import Path

from src.models.meetings import Meeting
from src.services.conflict_services import (
    ConflictService,
)


def build_meeting(
    event_id: str,
    subject: str,
    start_time: str,
    end_time: str,
    is_protected: bool = False,
    requires_ceo: bool = False,
) -> Meeting:

    return Meeting(
        event_id=event_id,
        subject=subject,
        organizer="ceo@company.com",
        start_time=datetime.fromisoformat(
            start_time
        ),
        end_time=datetime.fromisoformat(
            end_time
        ),
        is_protected=is_protected,
        requires_ceo=requires_ceo,
    )


def test_conflict_service() -> None:

    txt_file = (
        Path(__file__).parent
        / "conflict_test_cases.txt"
    )

    print("\n" + "=" * 80)
    print("CONFLICT TEST CASE DOCUMENT")
    print("=" * 80)

    print(
        txt_file.read_text(
            encoding="utf-8"
        )
    )

    json_file = (
        Path(__file__).parent
        / "mock_conflicts.json"
    )

    with open(
        json_file,
        encoding="utf-8"
    ) as file:

        scenarios = json.load(file)

    print("\n" + "=" * 80)
    print("EXECUTING CONFLICT TESTS")
    print("=" * 80)

    for scenario in scenarios:

        tc = scenario["test_case"]
        desc = scenario["description"]

        print(
            f"\n[{tc}] {desc}"
        )

        if tc == "TC-001":

            meeting = build_meeting(
                "EVT001",
                "Board Meeting",
                "2026-06-15T10:00:00",
                "2026-06-15T11:00:00"
            )

            existing = [
                build_meeting(
                    "EVT002",
                    "Vendor Meeting",
                    "2026-06-15T12:00:00",
                    "2026-06-15T13:00:00"
                )
            ]

        else:

            meeting = build_meeting(
                "EVT001",
                "Board Meeting",
                "2026-06-15T10:00:00",
                "2026-06-15T11:00:00"
            )

            existing = [
                build_meeting(
                    "EVT002",
                    "Vendor Meeting",
                    "2026-06-15T10:30:00",
                    "2026-06-15T11:30:00",
                    is_protected=(
                        tc == "TC-007"
                    ),
                    requires_ceo=(
                        tc == "TC-008"
                    )
                )
            ]

        result = (
            ConflictService
            .detect_conflict(
                meeting,
                existing
            )
        )

        print(
            f"Conflict: "
            f"{result.has_conflict}"
        )

        assert (
            result.has_conflict
            == scenario[
                "expected_conflict"
            ]
        )

        print(
            "Result: PASS"
        )

    print("\n" + "=" * 80)
    print("ADDITIONAL TESTS")
    print("=" * 80)

    protected = (
        ConflictService
        .has_protected_conflict(
            meeting,
            existing
        )
    )

    print(
        f"Protected Conflict: "
        f"{protected}"
    )

    ceo_conflict = (
        ConflictService
        .has_ceo_mandatory_conflict(
            meeting,
            existing
        )
    )

    print(
        f"CEO Conflict: "
        f"{ceo_conflict}"
    )

    print("\nPASS")