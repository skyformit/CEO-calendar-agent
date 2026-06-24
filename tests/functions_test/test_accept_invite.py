"""
Function Test:
Accept Invite Endpoint
"""

import json

import azure.functions as func

from src.functions.scheduler.functions import (
    accept_invite,
)


def test_accept_invite_success():

    payload = {
        "event_id": "EVT100"
    }

    req = func.HttpRequest(
        method="POST",
        url="/api/accept-invite",
        headers={
            "Content-Type": "application/json"
        },
        params={},
        body=json.dumps(
            payload
        ).encode(),
    )

    response = accept_invite(req)

    assert response.status_code == 200

    response_body = json.loads(
        response.get_body().decode()
    )

    assert response_body is not None


def test_accept_invite_missing_event_id():

    req = func.HttpRequest(
        method="POST",
        url="/api/accept-invite",
        headers={
            "Content-Type": "application/json"
        },
        params={},
        body=json.dumps({}).encode(),
    )

    response = accept_invite(req)

    assert response.status_code == 400

    response_body = json.loads(
        response.get_body().decode()
    )

    assert (
        response_body["success"]
        is False
    )

    assert (
        response_body["error"]
        == "event_id is required"
    )


def test_accept_invite_query_parameter():

    req = func.HttpRequest(
        method="POST",
        url="/api/accept-invite",
        headers={},
        params={
            "event_id": "EVT200"
        },
        body=b"",
    )

    response = accept_invite(req)

    assert response.status_code == 200