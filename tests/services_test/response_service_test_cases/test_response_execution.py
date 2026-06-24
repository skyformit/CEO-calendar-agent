from src.models.response import Response
from src.services.response_service import ResponseService


def test_response_execution():

    response = Response(
        response_id="RESP-001",
        invitation_id="INV-001",
        meeting_id="MEET-001",
        action="Accept",
        decision_reason="CEO attendance required.",
    )

    result = ResponseService.execute(
        response
    )

    assert result is True