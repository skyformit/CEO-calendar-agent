import pytest
from src.services.notification_services import NotificationService
from src.services.openai_services import InvitationAnalysis, OpenAIResponse, TokenUsage

def get_mock_response(content):
    return OpenAIResponse(content=content, usage=TokenUsage(prompt_tokens=10, completion_tokens=10, total_tokens=20))

def test_send_confirmation_request(mock_graph_service, mock_openai_service, mock_meeting):
    mock_openai_service.analyze_invitation.return_value = InvitationAnalysis(
        meeting_type="Vendor",
        strategic_topics=[],
        priority="LOW",
        summary="Vendor summary"
    )
    service = NotificationService(mock_graph_service, mock_openai_service)
    res = service.send_confirmation_request(mock_meeting)
    assert res.success is True
    assert res.recipient == "ceo@mock.com"

def test_send_confirmation_request_with_conflict(mock_graph_service, mock_openai_service, mock_meeting):
    mock_openai_service.analyze_invitation.return_value = InvitationAnalysis(
        meeting_type="Board",
        strategic_topics=[],
        priority="HIGH",
        summary="Board summary"
    )
    service = NotificationService(mock_graph_service, mock_openai_service)
    res = service.send_confirmation_request(mock_meeting)
    assert res.success is True
    assert "Confirm Meeting" in mock_graph_service._make_request.call_args[1]["json"]["message"]["subject"]

def test_send_rejection_notification(mock_graph_service, mock_openai_service, mock_meeting):
    mock_openai_service.generate_rejection_email.return_value = get_mock_response("Rejection Text")
    service = NotificationService(mock_graph_service, mock_openai_service)
    res = service.send_rejection_notification(mock_meeting, "No time")
    assert res.success is True
    assert res.recipient == "org@test.com"

def test_send_rejection_notification_with_reason(mock_graph_service, mock_openai_service, mock_meeting):
    mock_openai_service.generate_rejection_email.return_value = get_mock_response("Rejection with reason")
    service = NotificationService(mock_graph_service, mock_openai_service)
    res = service.send_rejection_notification(mock_meeting, "Traveling")
    assert res.success is True
    assert res.recipient == "org@test.com"

def test_send_acceptance_notification(mock_graph_service, mock_openai_service, mock_meeting):
    service = NotificationService(mock_graph_service, mock_openai_service)
    res = service.send_acceptance_notification(mock_meeting)
    assert res.success is True
    assert res.recipient == "org@test.com"

def test_send_conflict_alert(mock_graph_service, mock_openai_service, mock_meeting):
    mock_openai_service.generate_conflict_explanation.return_value = get_mock_response("Explanation")
    service = NotificationService(mock_graph_service, mock_openai_service)
    res = service.send_conflict_alert(mock_meeting, mock_meeting)
    assert res.success is True

def test_send_conflict_alert_high_priority(mock_graph_service, mock_openai_service, mock_meeting):
    mock_openai_service.generate_conflict_explanation.return_value = get_mock_response("Important conflict")
    service = NotificationService(mock_graph_service, mock_openai_service)
    res = service.send_conflict_alert(mock_meeting, mock_meeting)
    assert res.success is True
