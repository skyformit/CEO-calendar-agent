from datetime import datetime
from datetime import timedelta
from datetime import timezone

from src.models.meetings import Meeting
from src.models.response import Response
from src.services.response_service import (
    ResponseService,
)


def test_accept_response():

    print("\n" + "=" * 80)
    print("ACCEPT RESPONSE TEST")
    print("=" * 80)

    service = ResponseService()

    service.graph_service.settings.auto_respond_enabled = False

    meeting = Meeting(
        event_id="MEET-001",
        subject="Board Strategy Meeting",
        organizer="ceo@ecead.ae",
        organizer_name="CEO",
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
        meeting_type="BOARD",
        requires_ceo=True,
        is_protected=False,
        has_conflict=False,
    )

    response = Response(
        response_id="RESP-001",
        invitation_id="INV-001",
        meeting_id=meeting.event_id,
        action="Accept",
        decision_reason=(
            "CEO attendance required."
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
        f"Result: "
        f"{result}"
    )

    assert result is True