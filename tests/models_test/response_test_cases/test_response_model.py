"""
Tests for Response model.
"""

import json
from pathlib import Path

from src.models.response import Response


def test_response_model() -> None:

    txt_file = (
        Path(__file__).parent
        / "response_test_cases.txt"
    )

    print("\n" + "=" * 80)
    print("RESPONSE TEST CASE DOCUMENT")
    print("=" * 80)

    print(
        txt_file.read_text(
            encoding="utf-8"
        )
    )

    json_file = (
        Path(__file__).parent
        / "mock_responses.json"
    )

    with open(
        json_file,
        encoding="utf-8"
    ) as file:

        responses = json.load(file)

    print("\n" + "=" * 80)
    print("EXECUTING RESPONSE TESTS")
    print("=" * 80)

    for response_data in responses:

        test_case = response_data.get(
            "test_case"
        )

        description = response_data.get(
            "description"
        )

        print(
            f"\n[{test_case}] "
            f"{description}"
        )

        response_data.pop(
            "test_case",
            None
        )

        response_data.pop(
            "description",
            None
        )

        response = Response(
            **response_data
        )

        print(
            f"Response ID      : "
            f"{response.response_id}"
        )

        print(
            f"Action           : "
            f"{response.action}"
        )

        print(
            f"Status           : "
            f"{response.status}"
        )

        print(
            f"Decision Reason  : "
            f"{response.decision_reason}"
        )

        assert response.response_id
        assert response.invitation_id
        assert response.meeting_id
        assert response.action
        assert response.decision_reason

        print(
            "Result           : PASS"
        )

    print("\n" + "=" * 80)
    print("TEST EXECUTION SUMMARY")
    print("=" * 80)

    print(
        f"Total Test Cases : "
        f"{len(responses)}"
    )

    print(
        "Overall Result   : PASS"
    )