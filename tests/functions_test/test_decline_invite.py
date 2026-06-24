"""
Function Test:
Decline Invite Endpoint
"""

import json

import azure.functions as func

from src.functions.scheduler.functions import (
    decline_invite,
)


def test_decline_invite_success():

    payload = {
        "event_id": "EVT100"
    }

    req = func.HttpRequest(
        method="POST",
        url="/api/decline-invite",
        headers={
            "Content-Type": "application/json"
        },
        params={},
        body=json.dumps(
            payload
        ).encode(),
    )

    response = decline_invite(req)

    assert response.status_code == 200


def test_decline_invite_missing_event_id():

    req = func.HttpRequest(
        method="POST",
        url="/api/decline-invite",
        headers={},
        params={},
        body=b"{}",
    )

    response = decline_invite(req)

    assert response.status_code == 400