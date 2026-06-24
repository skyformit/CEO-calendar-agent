"""
Meeting Model Tests using JSON test data.
"""

import json
from pathlib import Path

from src.models.meetings import Meeting


def test_meeting_model_from_json() -> None:
    """
    Validate all mock meeting scenarios.
    """

    json_file = (
        Path(__file__).parent
        / "mock_meetings_data.json"
    )

    with open(
        json_file,
        encoding="utf-8"
    ) as file:

        meetings = json.load(file)

    print("\n" + "=" * 60)
    print("MEETING MODEL TEST")
    print("=" * 60)

    for meeting_data in meetings:

        meeting = Meeting(**meeting_data)

        print(
            f"{meeting_data['test_case']} : "
            f"{meeting.subject}"
        )

        assert meeting.subject
        assert meeting.organizer
        assert meeting.start_time
        assert meeting.end_time

    print(
        f"\nTotal Test Cases: "
        f"{len(meetings)}"
    )