import pytest
from datetime import datetime, timedelta, timezone
from src.services.graph_services import GraphService

def test_graph_pagination(mocker):
    service = GraphService()
    
    # First response has a nextLink
    response_1 = {
        "value": [{"id": "1"}, {"id": "2"}],
        "@odata.nextLink": "https://graph.microsoft.com/v1.0/users?$skiptoken=X"
    }
    # Second response has no nextLink
    response_2 = {
        "value": [{"id": "3"}]
    }
    
    mock_request = mocker.patch.object(service, "_make_request", side_effect=[response_1, response_2])
    
    results = service._make_paginated_request("GET", "https://graph.microsoft.com/v1.0/users", params={"$top": 2})
    
    assert len(results) == 3
    assert results[0]["id"] == "1"
    assert results[2]["id"] == "3"
    assert mock_request.call_count == 2
    
    # First call with params, second call without params (because nextLink contains them)
    mock_request.assert_any_call("GET", "https://graph.microsoft.com/v1.0/users", params={"$top": 2})
    mock_request.assert_any_call("GET", "https://graph.microsoft.com/v1.0/users?$skiptoken=X", params=None)


def test_token_cache(mocker):
    service = GraphService()
    
    # Set cached token to be valid (expires in 10 mins)
    service._cached_token = "valid_cached_token"
    service._token_expiry = datetime.now(timezone.utc) + timedelta(minutes=10)
    
    # Mock MSAL acquire so we can ensure it's NOT called
    mock_msal = mocker.patch("src.services.graph_services.msal.ConfidentialClientApplication.acquire_token_for_client")
    
    token = service.get_access_token()
    assert token == "valid_cached_token"
    mock_msal.assert_not_called()


def test_token_refresh(mocker):
    service = GraphService()
    
    # Set cached token to be EXPIRED (expired 5 mins ago)
    service._cached_token = "expired_token"
    service._token_expiry = datetime.now(timezone.utc) - timedelta(minutes=5)
    
    mock_app_instance = mocker.MagicMock()
    mock_app_instance.acquire_token_for_client.return_value = {
        "access_token": "new_refreshed_token",
        "expires_in": 3600
    }
    mocker.patch("src.services.graph_services.msal.ConfidentialClientApplication", return_value=mock_app_instance)
    
    token = service.get_access_token()
    
    assert token == "new_refreshed_token"
    mock_app_instance.acquire_token_for_client.assert_called_once()
    assert service._cached_token == "new_refreshed_token"
    assert service._token_expiry > datetime.now(timezone.utc)


def test_timeout_configuration(mocker):
    service = GraphService()
    service.settings.graph_timeout = 45  # Custom timeout
    
    # We need to mock session.request
    mock_session_request = mocker.patch.object(service.session, "request")
    mock_session_request.return_value.status_code = 200
    mock_session_request.return_value.text = '{"success": true}'
    mock_session_request.return_value.json.return_value = {"success": True}
    
    # mock token logic
    service._cached_token = "tok"
    service._token_expiry = datetime.now(timezone.utc) + timedelta(minutes=50)
    
    # make request should hit the mocked session with our custom timeout
    service._make_request("GET", "https://api")
    
    mock_session_request.assert_called_once()
    kwargs = mock_session_request.call_args[1]
    assert kwargs.get("timeout") == 45
