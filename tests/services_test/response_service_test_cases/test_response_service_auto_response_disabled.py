from src.models.response import Response
from src.services.response_service import ResponseService


def test_response_service_auto_response_disabled():

    service = ResponseService()

    response = Response(
        response_id="RESP-001",
        invitation_id="INV-001",
        meeting_id="MEET-001",
        action="Accept",
        decision_reason="CEO attendance required.",
    )

    result = service.execute(
        response
    )

    print("\n" + "=" * 80)
    print("AUTO RESPONSE DISABLED TEST")
    print("=" * 80)

    print(
        f"Action: {response.action}"
    )

    print(
        f"Reason: {response.decision_reason}"
    )

    assert result is True