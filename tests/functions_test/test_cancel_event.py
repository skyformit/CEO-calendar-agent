"""
Function Test:
Cancel Event Endpoint
"""

import json

import azure.functions as func

from src.functions.scheduler.functions import (
    cancel_event,
)


def test_cancel_event_success():

    req = func.HttpRequest(
        method="POST",
        url="/api/cancel-event",
        headers={
            "Content-Type": "application/json"
        },
        params={},
        body=json.dumps(
            {
                "event_id": "EVT100"
            }
        ).encode(),
    )

    response = cancel_event(req)

    assert response.status_code == 200


def test_cancel_event_missing_event_id():

    req = func.HttpRequest(
        method="POST",
        url="/api/cancel-event",
        headers={},
        params={},
        body=b"{}",
    )

    response = cancel_event(req)

    assert response.status_code == 400