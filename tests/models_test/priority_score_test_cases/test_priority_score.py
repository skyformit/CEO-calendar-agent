"""
Tests for PriorityScore model.
"""

import json
from pathlib import Path

from src.models.priority_score import PriorityScore


def test_priority_score_model() -> None:

    txt_file = (
        Path(__file__).parent
        / "priority_score_test_data.txt"
    )

    print("\n" + "=" * 80)
    print("PRIORITY SCORE TEST CASE DOCUMENT")
    print("=" * 80)

    print(
        txt_file.read_text(
            encoding="utf-8"
        )
    )

    json_file = (
        Path(__file__).parent
        / "mock_priority_score_data.json"
    )

    with open(
        json_file,
        encoding="utf-8"
    ) as file:

        scores = json.load(file)

    print("\n" + "=" * 80)
    print("EXECUTING PRIORITY SCORE TESTS")
    print("=" * 80)

    for score_data in scores:

        test_case = score_data.get(
            "test_case"
        )

        description = score_data.get(
            "description"
        )

        print(
            f"\n[{test_case}] "
            f"{description}"
        )

        score_data.pop(
            "test_case",
            None
        )

        score_data.pop(
            "description",
            None
        )

        priority_score = PriorityScore(
            **score_data
        )

        print(
            f"Meeting ID        : "
            f"{priority_score.meeting_id}"
        )

        print(
            f"Score             : "
            f"{priority_score.score}"
        )

        print(
            f"Priority Level    : "
            f"{priority_score.priority_level}"
        )

        print(
            f"Action            : "
            f"{priority_score.recommended_action}"
        )

        assert (
            priority_score.score >= 0
        )

        assert (
            priority_score.score <= 100
        )

        print(
            "Result            : PASS"
        )

    print("\n" + "=" * 80)
    print("TEST EXECUTION SUMMARY")
    print("=" * 80)

    print(
        f"Total Test Cases : "
        f"{len(scores)}"
    )

    print(
        "Overall Result   : PASS"
    )