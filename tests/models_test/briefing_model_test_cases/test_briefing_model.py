"""
Tests for Briefing model.

This test:
1. Prints the test case document.
2. Loads briefing test data from JSON.
3. Executes all briefing scenarios.
4. Displays results in console.
"""

import json
from pathlib import Path

from src.models.briefing import Briefing


def test_briefing_model() -> None:
    """
    Validate all briefing scenarios.
    """

    # =====================================================
    # Print Test Case Document
    # =====================================================

    txt_file = (
        Path(__file__).parent
        / "test_briefing_model.txt"
    )

    print("\n" + "=" * 80)
    print("BRIEFING TEST CASE DOCUMENT")
    print("=" * 80)

    print(
        txt_file.read_text(
            encoding="utf-8"
        )
    )

    # =====================================================
    # Load JSON Test Data
    # =====================================================

    json_file = (
        Path(__file__).parent
        / "mock_briefing_data.json"
    )

    with open(
        json_file,
        encoding="utf-8"
    ) as file:

        briefings = json.load(file)

    # =====================================================
    # Execute Test Cases
    # =====================================================

    print("\n" + "=" * 80)
    print("EXECUTING BRIEFING TEST CASES")
    print("=" * 80)

    for briefing_data in briefings:

        test_case = briefing_data.get(
            "test_case",
            "UNKNOWN"
        )

        description = briefing_data.get(
            "description",
            "UNKNOWN"
        )

        print(
            f"\n[{test_case}] "
            f"{description}"
        )

        # Remove metadata before model creation
        briefing_data.pop(
            "test_case",
            None
        )

        briefing_data.pop(
            "description",
            None
        )

        briefing = Briefing(
            **briefing_data
        )

        print(
            f"Date               : "
            f"{briefing.briefing_date}"
        )

        print(
            f"Total Meetings     : "
            f"{briefing.total_meetings}"
        )

        print(
            f"Conflict Count     : "
            f"{briefing.conflict_count}"
        )

        print(
            f"Briefing Status    : "
            f"{briefing.briefing_status}"
        )

        # Basic validation
        assert briefing.briefing_date is not None
        assert briefing.total_meetings >= 0
        assert briefing.conflict_count >= 0

        print("Result             : PASS")

    # =====================================================
    # Summary
    # =====================================================

    print("\n" + "=" * 80)
    print("TEST EXECUTION SUMMARY")
    print("=" * 80)

    print(
        f"Total Test Cases Executed : "
        f"{len(briefings)}"
    )

    print("Overall Result           : PASS")