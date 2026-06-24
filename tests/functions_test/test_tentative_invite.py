"""
Function Test:
Tentative Invite Endpoint
"""

import json

import azure.functions as func

from src.functions.scheduler.functions import (
    tentative_invite,
)


def test_tentative_invite_success():

    req = func.HttpRequest(
        method="POST",
        url="/api/tentative-invite",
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

    response = tentative_invite(req)

    assert response.status_code == 200


def test_tentative_invite_missing_event_id():

    req = func.HttpRequest(
        method="POST",
        url="/api/tentative-invite",
        headers={},
        params={},
        body=b"{}",
    )

    response = tentative_invite(req)

    assert response.status_code == 400