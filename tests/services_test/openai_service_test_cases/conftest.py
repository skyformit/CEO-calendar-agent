import pytest
from unittest.mock import MagicMock
import json
import os

@pytest.fixture(autouse=True)
def mock_settings(mocker):
    mock_settings = MagicMock()
    mock_settings.openai_api_key = "test-key"
    mock_settings.openai_endpoint = "https://test.openai.azure.com/"
    mock_settings.openai_deployment_name = "test-deployment"
    mocker.patch("src.services.openai_services.get_settings", return_value=mock_settings)

@pytest.fixture
def mock_responses():
    dir_path = os.path.dirname(os.path.realpath(__file__))
    file_path = os.path.join(dir_path, "mock_openai_responses.json")
    with open(file_path, "r") as f:
        return json.load(f)

@pytest.fixture
def mock_openai_client(mocker):
    mock_client = MagicMock()
    mocker.patch("src.services.openai_services.AzureOpenAI", return_value=mock_client)
    return mock_client
