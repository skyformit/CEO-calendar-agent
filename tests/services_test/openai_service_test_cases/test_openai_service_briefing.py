import pytest
from unittest.mock import MagicMock
from src.services.openai_services import OpenAIService, OpenAIResponse, TokenUsage
from src.models.meetings import Meeting
from datetime import datetime
import json

def get_mock_response(content):
    return OpenAIResponse(content=content, usage=TokenUsage(prompt_tokens=10, completion_tokens=10, total_tokens=20))

@pytest.fixture
def mock_meeting():
    return Meeting(
        subject="Test Meeting",
        body_preview="Body",
        organizer="org@test.com",
        attendees=[],
        start_time=datetime.now(),
        end_time=datetime.now(),
        importance="High"
    )

@pytest.fixture
def mock_meeting_external():
    return Meeting(
        subject="Vendor Call",
        body_preview="Discuss contract",
        organizer="org@test.com",
        attendees=["vendor@external.com"],
        start_time=datetime.now(),
        end_time=datetime.now(),
        importance="Normal"
    )

def test_summarize_meeting(mocker, mock_responses, mock_meeting):
    mocker.patch.object(OpenAIService, "generate_text", return_value=get_mock_response(mock_responses["meeting_summary"]))
    service = OpenAIService()
    result = service.summarize_meeting(mock_meeting)
    assert result.content == mock_responses["meeting_summary"]

def test_summarize_empty_meeting(mocker, mock_responses):
    empty_meeting = Meeting(subject="", body_preview="", organizer="", attendees=[], start_time=datetime.now(), end_time=datetime.now())
    mocker.patch.object(OpenAIService, "generate_text", return_value=get_mock_response(mock_responses["meeting_summary"]))
    service = OpenAIService()
    result = service.summarize_meeting(empty_meeting)
    assert result.content == mock_responses["meeting_summary"]

def test_extract_strategic_topics(mocker, mock_responses):
    mocker.patch.object(OpenAIService, "generate_json", return_value={"topics": ["AI", "Funding"]})
    service = OpenAIService()
    result = service.extract_strategic_topics("Sub", "Body")
    assert result == ["AI", "Funding"]

def test_extract_multiple_topics(mocker):
    mocker.patch.object(OpenAIService, "generate_json", return_value={"topics": ["AI", "Funding"]})
    service = OpenAIService()
    result = service.extract_strategic_topics("Sub", "Body")
    assert result == ["AI", "Funding"]

def test_extract_no_topics(mocker):
    mocker.patch.object(OpenAIService, "generate_json", return_value={})
    service = OpenAIService()
    result = service.extract_strategic_topics("Sub", "Body")
    assert result == []

def test_generate_daily_briefing(mocker, mock_responses, mock_meeting):
    mock_payload = {
        "overview": "You have 3 meetings today",
        "summaries": ["sum"],
        "conflicts": [],
        "reminders": []
    }
    mocker.patch.object(OpenAIService, "generate_json", return_value=mock_payload)
    service = OpenAIService()
    result = service.generate_daily_briefing([mock_meeting])
    assert result.overview == mock_payload["overview"]

def test_generate_daily_briefing_empty(mocker, mock_responses):
    mock_payload = {
        "overview": "No meetings",
        "summaries": [],
        "conflicts": [],
        "reminders": []
    }
    mocker.patch.object(OpenAIService, "generate_json", return_value=mock_payload)
    service = OpenAIService()
    result = service.generate_daily_briefing([])
    assert result.overview == mock_payload["overview"]

def test_generate_daily_briefing_multiple_meetings(mocker, mock_responses, mock_meeting):
    mock_payload = {
        "overview": "Multiple",
        "summaries": ["1", "2"],
        "conflicts": [],
        "reminders": []
    }
    mocker.patch.object(OpenAIService, "generate_json", return_value=mock_payload)
    service = OpenAIService()
    result = service.generate_daily_briefing([mock_meeting, mock_meeting])
    assert result.overview == mock_payload["overview"]

def test_daily_briefing_with_external_attendees(mocker, mock_responses, mock_meeting_external):
    mock_payload = {
        "overview": "External",
        "summaries": ["1"],
        "conflicts": [],
        "reminders": []
    }
    mock_gen = mocker.patch.object(OpenAIService, "generate_json", return_value=mock_payload)
    service = OpenAIService()
    result = service.generate_daily_briefing([mock_meeting_external])
    assert result.overview == mock_payload["overview"]
    called_prompt = mock_gen.call_args[0][0]
    assert "external_attendees\": 1" in called_prompt

def test_daily_briefing_with_conflicts(mocker, mock_responses, mock_meeting):
    mock_payload = {
        "overview": "Conflicts present",
        "summaries": ["1"],
        "conflicts": ["Double booked"],
        "reminders": []
    }
    mocker.patch.object(OpenAIService, "generate_json", return_value=mock_payload)
    service = OpenAIService()
    result = service.generate_daily_briefing([mock_meeting, mock_meeting])
    assert result.conflicts == ["Double booked"]
