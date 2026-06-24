import pytest
import msal
from unittest.mock import MagicMock
from src.services.graph_services import GraphService
from requests.exceptions import HTTPError

def test_get_access_token_success(mocker):
    mock_app = mocker.MagicMock()
    mock_app.acquire_token_for_client.return_value = {"access_token": "mock_token"}
    mocker.patch("src.services.graph_services.msal.ConfidentialClientApplication", return_value=mock_app)
    service = GraphService()
    token = service.get_access_token()
    assert token == "mock_token"

def test_get_access_token_failure(mocker):
    mock_app = mocker.MagicMock()
    mock_app.acquire_token_for_client.return_value = {"error": "invalid_client"}
    mocker.patch("src.services.graph_services.msal.ConfidentialClientApplication", return_value=mock_app)
    service = GraphService()
    with pytest.raises(RuntimeError) as exc_info:
        service.get_access_token()
    assert "Authentication Failed" in str(exc_info.value)

def test_make_request_get(mocker):
    mocker.patch.object(GraphService, "get_access_token", return_value="mock_token")
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.text = '{"success": true}'
    mock_response.json.return_value = {"success": True}
    mocker.patch("src.services.graph_services.Session.request", return_value=mock_response)
    
    service = GraphService()
    result = service._make_request("GET", "https://api.endpoint")
    assert result == {"success": True}

def test_make_request_post(mocker):
    mocker.patch.object(GraphService, "get_access_token", return_value="mock_token")
    mock_response = MagicMock()
    mock_response.status_code = 201
    mock_response.text = '{"created": true}'
    mock_response.json.return_value = {"created": True}
    mock_request = mocker.patch("src.services.graph_services.Session.request", return_value=mock_response)
    
    service = GraphService()
    payload = {"data": "value"}
    result = service._make_request("POST", "https://api.endpoint", payload=payload)
    
    assert result == {"created": True}
    mock_request.assert_called_once()
    assert mock_request.call_args[1]["json"] == payload

def test_make_request_empty_response(mocker):
    mocker.patch.object(GraphService, "get_access_token", return_value="mock_token")
    mock_response = MagicMock()
    mock_response.status_code = 204
    mock_response.text = ""
    mocker.patch("src.services.graph_services.Session.request", return_value=mock_response)
    
    service = GraphService()
    result = service._make_request("DELETE", "https://api.endpoint")
    assert result == {}

def test_make_request_http_error(mocker):
    mocker.patch.object(GraphService, "get_access_token", return_value="mock_token")
    mock_response = MagicMock()
    mock_response.status_code = 500
    mock_response.raise_for_status.side_effect = HTTPError("Internal Server Error")
    mocker.patch("src.services.graph_services.Session.request", return_value=mock_response)
    
    service = GraphService()
    with pytest.raises(HTTPError):
        service._make_request("GET", "https://api.endpoint")
