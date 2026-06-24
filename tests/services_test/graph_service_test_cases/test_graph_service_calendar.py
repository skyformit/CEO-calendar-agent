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

def test_get_today_events(mocker, mock_calendar):
    mock_make_request = mocker.patch.object(GraphService, "_make_request", return_value=mock_calendar["today_events"])
    service = GraphService()
    events = service.get_today_events()
    
    assert len(events) == 1
    assert events[0]["id"] == "EVT001"
    mock_make_request.assert_called_once()
    assert "startDateTime" in mock_make_request.call_args[1]["params"]

def test_get_today_events_empty(mocker, mock_calendar):
    mocker.patch.object(GraphService, "_make_request", return_value=mock_calendar["today_events_empty"])
    service = GraphService()
    events = service.get_today_events()
    
    assert events == []
