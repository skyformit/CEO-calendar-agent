from datetime import datetime
from datetime import timedelta
from datetime import timezone

from src.models.meetings import Meeting

from src.workflows.invitation_response_workflow import (
    InvitationResponseWorkflow,
)


def test_invitation_response_workflow():

    workflow = InvitationResponseWorkflow()

    existing_meetings = []

    incoming_meeting = Meeting(
        event_id="BOARD-001",
        subject="Board Strategy Meeting",
        organizer="chairman@ecead.ae",
        organizer_name="Board Chairman",
        attendees=[
            "ceo@ecead.ae",
        ],
        external_attendees=[],
        start_time=datetime.now(timezone.utc),
        end_time=datetime.now(timezone.utc)
        + timedelta(hours=1),
        location="Board Room",
        meeting_type="BOARD",
        importance="High",
        requires_ceo=True,
        is_protected=False,
        has_conflict=False,
        is_recurring=False,
        status="Pending",
    )

    response = (
        workflow.process_invitation(
            incoming_meeting,
            existing_meetings,
        )
    )

    print("\n" + "=" * 80)
    print("INVITATION RESPONSE WORKFLOW TEST")
    print("=" * 80)

    print(
        f"Meeting: "
        f"{incoming_meeting.subject}"
    )

    print(
        f"Meeting Type: "
        f"{incoming_meeting.meeting_type}"
    )

    print(
        f"Requires CEO: "
        f"{incoming_meeting.requires_ceo}"
    )

    print(
        f"\nAction: "
        f"{response.action}"
    )

    print(
        f"Reason: "
        f"{response.decision_reason}"
    )

    assert response is not None

    assert response.action in [
        "Accept",
        "Review",
        "Tentative",
    ]