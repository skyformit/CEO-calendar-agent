import pytest
import json
import os
from unittest.mock import MagicMock
from src.services.graph_services import GraphService
from src.services.openai_services import OpenAIService
from src.models.meetings import Meeting
from datetime import datetime

@pytest.fixture(autouse=True)
def mock_settings(mocker):
    mock_settings = MagicMock()
    mock_settings.ceo_email = "ceo@mock.com"
    mocker.patch("src.services.notification_services.get_settings", return_value=mock_settings)

@pytest.fixture
def mock_notifications_data():
    dir_path = os.path.dirname(os.path.realpath(__file__))
    file_path = os.path.join(dir_path, "mock_notifications.json")
    with open(file_path, "r") as f:
        return json.load(f)

@pytest.fixture
def mock_graph_service():
    return MagicMock(spec=GraphService)

@pytest.fixture
def mock_openai_service():
    return MagicMock(spec=OpenAIService)

@pytest.fixture
def mock_meeting():
    return Meeting(
        subject="Test Meeting",
        body_preview="Body",
        organizer="org@test.com",
        attendees=["org@test.com"],
        start_time=datetime.now(),
        end_time=datetime.now()
    )
