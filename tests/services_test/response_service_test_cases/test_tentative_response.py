from datetime import datetime
from datetime import timedelta
from datetime import timezone

from src.models.meetings import Meeting
from src.models.response import Response
from src.services.response_service import (
    ResponseService,
)


def test_tentative_response():

    print("\n" + "=" * 80)
    print("TENTATIVE RESPONSE TEST")
    print("=" * 80)

    service = ResponseService()

    service.graph_service.settings.auto_respond_enabled = False

    meeting = Meeting(
        event_id="MEET-003",
        subject="Customer Follow-up Meeting",
        organizer="sales@ecead.ae",
        organizer_name="Sales Manager",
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
        has_conflict=True,
    )

    response = Response(
        response_id="RESP-003",
        invitation_id="INV-003",
        meeting_id=meeting.event_id,
        action="Tentative",
        decision_reason=(
            "Conflict detected. "
            "Tentative pending review."
        ),
        confidence_score=0.90,
        response_message=(
            "Meeting marked tentative."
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