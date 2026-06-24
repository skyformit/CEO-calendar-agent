"""
Tests for ConflictResult model.
"""

import json
from pathlib import Path

from src.models.conflict_result import (
    ConflictResult
)


def test_conflict_result_model() -> None:
    """
    Validate all ConflictResult scenarios.
    """

    # ==========================================================
    # Print Test Case Document
    # ==========================================================

    txt_file = (
        Path(__file__).parent
        / "conflict_result_test_cases.txt"
    )

    print("\n" + "=" * 80)
    print("CONFLICT RESULT TEST CASE DOCUMENT")
    print("=" * 80)

    print(
        txt_file.read_text(
            encoding="utf-8"
        )
    )

    # ==========================================================
    # Load JSON Test Data
    # ==========================================================

    json_file = (
        Path(__file__).parent
        / "mock_conflict_results.json"
    )

    with open(
        json_file,
        encoding="utf-8"
    ) as file:

        conflict_results = json.load(file)

    # ==========================================================
    # Execute Test Cases
    # ==========================================================

    print("\n" + "=" * 80)
    print("EXECUTING CONFLICT RESULT TESTS")
    print("=" * 80)

    for result_data in conflict_results:

        test_case = result_data.get(
            "test_case",
            "UNKNOWN"
        )

        description = result_data.get(
            "description",
            "UNKNOWN"
        )

        print(
            f"\n[{test_case}] "
            f"{description}"
        )

        # Remove metadata
        result_data.pop(
            "test_case",
            None
        )

        result_data.pop(
            "description",
            None
        )

        conflict_result = ConflictResult(
            **result_data
        )

        print(
            f"Has Conflict          : "
            f"{conflict_result.has_conflict}"
        )

        print(
            f"Primary Meeting ID    : "
            f"{conflict_result.primary_meeting_id}"
        )

        print(
            f"Conflicting Meeting ID: "
            f"{conflict_result.conflicting_meeting_id}"
        )

        print(
            f"Overlap Minutes       : "
            f"{conflict_result.overlap_minutes}"
        )

        print(
            f"Conflict Reason       : "
            f"{conflict_result.conflict_reason}"
        )

        # ======================================================
        # Assertions
        # ======================================================

        assert (
            conflict_result.primary_meeting_id
            is not None
        )

        assert (
            conflict_result.overlap_minutes
            >= 0
        )

        if conflict_result.has_conflict:

            assert (
                conflict_result
                .conflicting_meeting_id
                is not None
            )

        print(
            "Result                : PASS"
        )

    # ==========================================================
    # Summary
    # ==========================================================

    print("\n" + "=" * 80)
    print("TEST EXECUTION SUMMARY")
    print("=" * 80)

    print(
        f"Total Test Cases : "
        f"{len(conflict_results)}"
    )

    print(
        "Overall Result   : PASS"
    )