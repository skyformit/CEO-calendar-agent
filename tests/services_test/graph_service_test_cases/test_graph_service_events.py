import pytest
import json
import os
from unittest.mock import MagicMock
from src.services.graph_services import GraphService

@pytest.fixture
def mock_calendar():
    dir_path = os.path.dirname(os.path.realpath(__file__))
    file_path = os.path.join(dir_path, "mock_calendar_events.json")
    with open(file_path, "r") as f:
        return json.load(f)

def test_get_event(mocker, mock_calendar):
    mock_make_request = mocker.patch.object(GraphService, "_make_request", return_value=mock_calendar["single_event"])
    service = GraphService()
    event = service.get_event("EVT001")
    
    assert event["id"] == "EVT001"
    mock_make_request.assert_called_once_with(
        "GET",
        f"{service.settings.graph_base_url}/users/{service.settings.ceo_email}/events/EVT001"
    )

def test_delete_event(mocker):
    mock_make_request = mocker.patch.object(GraphService, "_make_request", return_value={})
    service = GraphService()
    result = service.delete_event("EVT001")
    
    assert result is True
    mock_make_request.assert_called_once_with(
        "DELETE",
        f"{service.settings.graph_base_url}/users/{service.settings.ceo_email}/events/EVT001"
    )

def test_create_event(mocker, mock_calendar):
    payload = mock_calendar["event_create"]
    mock_make_request = mocker.patch.object(GraphService, "_make_request", return_value=payload)
    service = GraphService()
    result = service.create_event(payload)
    
    assert result == payload
    mock_make_request.assert_called_once_with(
        "POST",
        f"{service.settings.graph_base_url}/users/{service.settings.ceo_email}/events",
        payload=payload
    )

def test_update_event(mocker, mock_calendar):
    payload = mock_calendar["event_update"]
    mock_make_request = mocker.patch.object(GraphService, "_make_request", return_value=payload)
    service = GraphService()
    result = service.update_event("EVT001", payload)
    
    assert result == payload
    mock_make_request.assert_called_once_with(
        "PATCH",
        f"{service.settings.graph_base_url}/users/{service.settings.ceo_email}/events/EVT001",
        payload=payload
    )
