from datetime import datetime
from datetime import timedelta
from datetime import timezone

from src.models.meetings import Meeting
from src.models.response import Response
from src.services.response_service import (
    ResponseService,
)


def test_decline_response():

    print("\n" + "=" * 80)
    print("DECLINE RESPONSE TEST")
    print("=" * 80)

    service = ResponseService()

    service.graph_service.settings.auto_respond_enabled = False

    meeting = Meeting(
        event_id="MEET-002",
        subject="Weekly Internal Sync",
        organizer="manager@ecead.ae",
        organizer_name="Manager",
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
        meeting_type="INTERNAL",
        requires_ceo=False,
        is_protected=False,
        has_conflict=False,
    )

    response = Response(
        response_id="RESP-002",
        invitation_id="INV-002",
        meeting_id=meeting.event_id,
        action="Decline",
        decision_reason=(
            "Low-priority meeting."
        ),
        confidence_score=1.0,
        response_message=(
            "Meeting declined."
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
        f"Result: "
        f"{result}"
    )

    assert result is True