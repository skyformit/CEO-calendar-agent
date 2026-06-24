import pytest
import json
import os
from unittest.mock import MagicMock
from src.services.graph_services import GraphService

@pytest.fixture
def mock_users():
    dir_path = os.path.dirname(os.path.realpath(__file__))
    file_path = os.path.join(dir_path, "mock_users.json")
    with open(file_path, "r") as f:
        return json.load(f)

def test_get_user(mocker, mock_users):
    mock_make_request = mocker.patch.object(GraphService, "_make_request", return_value=mock_users["ceo_profile"])
    service = GraphService()
    result = service.get_user()
    
    assert result == mock_users["ceo_profile"]
    mock_make_request.assert_called_once_with("GET", f"{service.settings.graph_base_url}/users/{service.settings.ceo_email}")

def test_list_users(mocker, mock_users):
    mock_make_request = mocker.patch.object(GraphService, "_make_request", return_value=mock_users["list_users"])
    service = GraphService()
    result = service.list_users()
    
    assert result == mock_users["list_users"].get("value", [])
    mock_make_request.assert_called_once_with("GET", f"{service.settings.graph_base_url}/users", params={"$top": 20})
