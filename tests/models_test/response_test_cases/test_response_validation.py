from pydantic import ValidationError
import pytest

from src.models.response import Response


def test_confidence_above_one():

    with pytest.raises(ValidationError):

        Response(
            response_id="R1",
            invitation_id="I1",
            meeting_id="M1",
            action="Accept",
            decision_reason="Test",
            confidence_score=1.5
        )


def test_confidence_below_zero():

    with pytest.raises(ValidationError):

        Response(
            response_id="R2",
            invitation_id="I2",
            meeting_id="M2",
            action="Accept",
            decision_reason="Test",
            confidence_score=-0.1
        )