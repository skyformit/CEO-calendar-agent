import pytest
from src.services.notification_services import NotificationService, EmailPayload, NotificationException

def test_send_email_graph_failure(mock_graph_service, mock_openai_service):
    mock_graph_service._make_request.side_effect = Exception("500 Error")
    service = NotificationService(mock_graph_service, mock_openai_service)
    payload = EmailPayload(to="test@test.com", subject="Sub", body="Body")
    with pytest.raises(Exception):
        service.send_email(payload)

def test_graph_api_timeout(mock_graph_service, mock_openai_service):
    mock_graph_service._make_request.side_effect = TimeoutError("Timeout")
    service = NotificationService(mock_graph_service, mock_openai_service)
    payload = EmailPayload(to="test@test.com", subject="Sub", body="Body")
    with pytest.raises(TimeoutError):
        service.send_email(payload)

def test_graph_api_authentication_error(mock_graph_service, mock_openai_service):
    mock_graph_service._make_request.side_effect = Exception("Authentication failed")
    service = NotificationService(mock_graph_service, mock_openai_service)
    payload = EmailPayload(to="test@test.com", subject="Sub", body="Body")
    with pytest.raises(NotificationException) as e:
        service.send_email(payload)
    assert "Authentication failed" in str(e.value)

def test_mail_delivery_failure(mock_graph_service, mock_openai_service):
    mock_graph_service._make_request.side_effect = Exception("Unknown delivery failure")
    service = NotificationService(mock_graph_service, mock_openai_service)
    payload = EmailPayload(to="test@test.com", subject="Sub", body="Body")
    with pytest.raises(NotificationException) as e:
        service.send_email(payload)
    assert "Unknown delivery failure" in str(e.value)

def test_retry_execution(mock_graph_service, mock_openai_service):
    # Simulate failing twice, passing on third
    mock_graph_service._make_request.side_effect = [Exception("429 Too Many Requests"), Exception("502 Bad Gateway"), None]
    service = NotificationService(mock_graph_service, mock_openai_service)
    payload = EmailPayload(to="test@test.com", subject="Sub", body="Body")
    res = service.send_email(payload)
    assert res.success is True
    assert mock_graph_service._make_request.call_count == 3
