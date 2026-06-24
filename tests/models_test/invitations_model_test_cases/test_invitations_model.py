"""
Tests for Invitation model.
"""

import json
from pathlib import Path

from src.models.invitations import Invitation


def test_invitation_model() -> None:

    txt_file = (
        Path(__file__).parent
        / "test_invitation_model.txt"
    )

    print("\n" + "=" * 80)
    print("INVITATION TEST CASE DOCUMENT")
    print("=" * 80)

    print(
        txt_file.read_text(
            encoding="utf-8"
        )
    )

    json_file = (
        Path(__file__).parent
        / "mock_invitations_data.json"
    )

    with open(
        json_file,
        encoding="utf-8"
    ) as file:

        invitations = json.load(file)

    print("\n" + "=" * 80)
    print("EXECUTING INVITATION TESTS")
    print("=" * 80)

    for invitation_data in invitations:

        test_case = invitation_data.get(
            "test_case"
        )

        description = invitation_data.get(
            "description"
        )

        print(
            f"\n[{test_case}] "
            f"{description}"
        )

        invitation_data.pop(
            "test_case",
            None
        )

        invitation_data.pop(
            "description",
            None
        )

        invitation = Invitation(
            **invitation_data
        )

        print(
            f"Invitation ID     : "
            f"{invitation.invitation_id}"
        )

        print(
            f"Organizer         : "
            f"{invitation.organizer_email}"
        )

        print(
            f"Response Status   : "
            f"{invitation.response_status}"
        )

        print(
            f"Meeting Subject   : "
            f"{invitation.meeting.subject}"
        )

        assert (
            invitation.invitation_id
            is not None
        )

        assert (
            invitation.meeting
            is not None
        )

        print("Result            : PASS")

    print("\n" + "=" * 80)
    print("TEST EXECUTION SUMMARY")
    print("=" * 80)

    print(
        f"Total Test Cases : "
        f"{len(invitations)}"
    )

    print("Overall Result   : PASS")