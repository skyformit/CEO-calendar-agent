import pytest
from src.services.graph_services import GraphService

def test_accept_meeting(mocker):
    mock_make_request = mocker.patch.object(GraphService, "_make_request", return_value={})
    service = GraphService()
    result = service.accept_meeting("EVT001", "Accepting")
    
    assert result is True
    mock_make_request.assert_called_once_with(
        "POST",
        f"{service.settings.graph_base_url}/users/{service.settings.ceo_email}/events/EVT001/accept",
        payload={"comment": "Accepting", "sendResponse": True}
    )

def test_decline_meeting(mocker):
    mock_make_request = mocker.patch.object(GraphService, "_make_request", return_value={})
    service = GraphService()
    result = service.decline_meeting("EVT001", "Declining")
    
    assert result is True
    mock_make_request.assert_called_once_with(
        "POST",
        f"{service.settings.graph_base_url}/users/{service.settings.ceo_email}/events/EVT001/decline",
        payload={"comment": "Declining", "sendResponse": True}
    )

def test_tentative_meeting(mocker):
    mock_make_request = mocker.patch.object(GraphService, "_make_request", return_value={})
    service = GraphService()
    result = service.tentative_meeting("EVT001", "Tentative")
    
    assert result is True
    mock_make_request.assert_called_once_with(
        "POST",
        f"{service.settings.graph_base_url}/users/{service.settings.ceo_email}/events/EVT001/tentativelyAccept",
        payload={"comment": "Tentative", "sendResponse": True}
    )
