from datetime import datetime
from datetime import timedelta
from datetime import timezone

from src.models.meetings import Meeting
from src.models.response import Response
from src.services.response_service import (
    ResponseService,
)


def test_response_failure():

    print("\n" + "=" * 80)
    print("RESPONSE FAILURE TEST")
    print("=" * 80)

    service = ResponseService()

    service.graph_service.settings.auto_respond_enabled = True

    def mock_accept_meeting(
        meeting_id,
        comment,
    ):

        raise RuntimeError(
            "Graph API unavailable"
        )

    service.graph_service.accept_meeting = (
        mock_accept_meeting
    )

    meeting = Meeting(
        event_id="MEET-006",
        subject="Critical Customer Meeting",
        organizer="customer@company.com",
        organizer_name="Customer",
        attendees=[],
        external_attendees=[],
        start_time=datetime.now(
            timezone.utc
        ),
        end_time=datetime.now(
            timezone.utc
        ) + timedelta(
            hours=1
        ),
        meeting_type="CUSTOMER",
        requires_ceo=False,
        is_protected=False,
        has_conflict=False,
    )

    response = Response(
        response_id="RESP-006",
        invitation_id="INV-006",
        meeting_id=meeting.event_id,
        action="Accept",
        decision_reason=(
            "High priority meeting."
        ),
        confidence_score=1.0,
        response_message=(
            "Meeting accepted."
        ),
        status="Pending",
        graph_request_id=None,
        error_message=None,
        overridden=False,
        override_reason=None,
        overridden_by=None,
        created_at=datetime.utcnow(),
        processed_at=None,
        decision_engine_version="2.0",
        generated_by="DecisionService",
    )

    result = service.execute(
        response
    )

    print(
        f"Meeting: "
        f"{meeting.subject}"
    )

    print(
        f"Action: "
        f"{response.action}"
    )

    print(
        f"Status: "
        f"{response.status}"
    )

    print(
        f"Error: "
        f"{response.error_message}"
    )

    print(
        f"Result: "
        f"{result}"
    )

    assert result is False

    assert (
        response.status
        == "Failed"
    )

    assert (
        response.error_message
        is not None
    )