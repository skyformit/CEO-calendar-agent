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
        end_time=datetime.now()
    )

@pytest.fixture
def mock_board_meeting():
    return Meeting(
        subject="Board of Directors",
        body_preview="Quarterly review",
        organizer="chairman@board.com",
        attendees=[],
        start_time=datetime.now(),
        end_time=datetime.now()
    )

@pytest.fixture
def mock_vendor_meeting():
    return Meeting(
        subject="Vendor Sync",
        body_preview="Weekly catchup",
        organizer="rep@vendor.com",
        attendees=["rep@vendor.com"],
        start_time=datetime.now(),
        end_time=datetime.now()
    )

def test_priority_high(mocker, mock_responses, mock_meeting):
    mocker.patch.object(OpenAIService, "generate_json", return_value=json.loads(mock_responses["high_priority_analysis"]))
    service = OpenAIService()
    result = service.calculate_priority_assistance(mock_meeting)
    assert result.priority == "HIGH"
    assert result.score == 95

def test_priority_medium(mocker, mock_responses, mock_meeting):
    mocker.patch.object(OpenAIService, "generate_json", return_value=json.loads(mock_responses["medium_priority_analysis"]))
    service = OpenAIService()
    result = service.calculate_priority_assistance(mock_meeting)
    assert result.priority == "MEDIUM"

def test_priority_low(mocker, mock_responses, mock_meeting):
    mocker.patch.object(OpenAIService, "generate_json", return_value=json.loads(mock_responses["low_priority_analysis"]))
    service = OpenAIService()
    result = service.calculate_priority_assistance(mock_meeting)
    assert result.priority == "LOW"

def test_conflict_explanation(mocker, mock_responses, mock_meeting):
    mocker.patch.object(OpenAIService, "generate_text", return_value=get_mock_response(mock_responses["conflict_explanation"]))
    service = OpenAIService()
    result = service.generate_conflict_explanation(mock_meeting, mock_meeting)
    assert result.content == mock_responses["conflict_explanation"]

def test_generate_rejection_email(mocker, mock_responses, mock_meeting):
    mocker.patch.object(OpenAIService, "generate_text", return_value=get_mock_response(mock_responses["rejection_email"]))
    service = OpenAIService()
    result = service.generate_rejection_email(mock_meeting, "Conflict")
    assert result.content == mock_responses["rejection_email"]

def test_generate_rejection_email_with_reason(mocker, mock_responses, mock_meeting):
    mocker.patch.object(OpenAIService, "generate_text", return_value=get_mock_response(mock_responses["rejection_email"]))
    service = OpenAIService()
    result = service.generate_rejection_email(mock_meeting, "I am traveling")
    assert result.content == mock_responses["rejection_email"]

def test_analyze_invitation(mocker, mock_responses, mock_meeting):
    mocker.patch.object(OpenAIService, "generate_json", return_value=json.loads(mock_responses["invitation_analysis"]))
    service = OpenAIService()
    result = service.analyze_invitation(mock_meeting)
    assert result.meeting_type == "Strategy"

def test_analyze_invitation_board_meeting(mocker, mock_responses, mock_board_meeting):
    mocker.patch.object(OpenAIService, "generate_json", return_value=json.loads(mock_responses["invitation_analysis"]))
    service = OpenAIService()
    result = service.analyze_invitation(mock_board_meeting)
    assert result.priority == "HIGH"

def test_analyze_invitation_vendor_meeting(mocker, mock_responses, mock_vendor_meeting):
    payload = json.loads(mock_responses["invitation_analysis"])
    payload["priority"] = "LOW"
    mocker.patch.object(OpenAIService, "generate_json", return_value=payload)
    service = OpenAIService()
    result = service.analyze_invitation(mock_vendor_meeting)
    assert result.priority == "LOW"

def test_board_meeting_priority(mocker, mock_responses, mock_board_meeting):
    mocker.patch.object(OpenAIService, "generate_json", return_value=json.loads(mock_responses["high_priority_analysis"]))
    service = OpenAIService()
    result = service.calculate_priority_assistance(mock_board_meeting)
    assert result.priority == "HIGH"

def test_vendor_meeting_priority(mocker, mock_responses, mock_vendor_meeting):
    mocker.patch.object(OpenAIService, "generate_json", return_value=json.loads(mock_responses["low_priority_analysis"]))
    service = OpenAIService()
    result = service.calculate_priority_assistance(mock_vendor_meeting)
    assert result.priority == "LOW"

def test_external_attendee_priority(mocker, mock_vendor_meeting):
    mock_payload = {"score": 30, "reason": "External vendor", "priority": "LOW"}
    mock_gen = mocker.patch.object(OpenAIService, "generate_json", return_value=mock_payload)
    service = OpenAIService()
    result = service.calculate_priority_assistance(mock_vendor_meeting)
    assert result.priority == "LOW"
    called_prompt = mock_gen.call_args[0][0]
    assert "External Attendees: 1" in called_prompt
