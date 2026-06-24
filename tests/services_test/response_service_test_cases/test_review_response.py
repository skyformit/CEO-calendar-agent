from datetime import datetime
from datetime import timedelta
from datetime import timezone

from src.models.meetings import Meeting
from src.models.response import Response
from src.services.response_service import (
    ResponseService,
)


def test_review_response():

    print("\n" + "=" * 80)
    print("REVIEW RESPONSE TEST")
    print("=" * 80)

    service = ResponseService()

    service.graph_service.settings.auto_respond_enabled = False

    meeting = Meeting(
        event_id="MEET-004",
        subject="Board Governance Meeting",
        organizer="chairman@ecead.ae",
        organizer_name="Board Chairman",
        attendees=[],
        external_attendees=[],
        start_time=datetime.now(
            timezone.utc
        ),
        end_time=datetime.now(
            timezone.utc
        ) + timedelta(
            hours=2
        ),
        meeting_type="BOARD",
        requires_ceo=True,
        is_protected=False,
        has_conflict=True,
    )

    response = Response(
        response_id="RESP-004",
        invitation_id="INV-004",
        meeting_id=meeting.event_id,
        action="Review",
        decision_reason=(
            "Board meeting requires "
            "executive review."
        ),
        confidence_score=0.95,
        response_message=(
            "Manual review required."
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
        f"Reason: "
        f"{response.decision_reason}"
    )

    print(
        f"Result: "
        f"{result}"
    )

    assert result is True