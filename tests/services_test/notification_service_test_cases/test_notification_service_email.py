import pytest
from src.services.notification_services import NotificationService, EmailPayload, NotificationException
from pydantic import ValidationError

def test_send_email_success(mock_graph_service, mock_openai_service):
    service = NotificationService(mock_graph_service, mock_openai_service)
    payload = EmailPayload(to="test@test.com", subject="Sub", body="Body")
    res = service.send_email(payload)
    assert res.success is True
    assert res.recipient == "test@test.com"
    mock_graph_service._make_request.assert_called_once()

def test_send_email_invalid_recipient():
    with pytest.raises(ValidationError):
        EmailPayload(to="test", subject="Sub", body="Body")

def test_send_email_missing_at_symbol(mock_graph_service, mock_openai_service):
    service = NotificationService(mock_graph_service, mock_openai_service)
    payload = EmailPayload(to="invalid_email", subject="Sub", body="Body")
    with pytest.raises(NotificationException) as e:
        service.send_email(payload)
    assert "Invalid recipient" in str(e.value)

def test_send_email_empty_subject(mock_graph_service, mock_openai_service):
    service = NotificationService(mock_graph_service, mock_openai_service)
    payload = EmailPayload(to="test@test.com", subject=" ", body="Body")
    with pytest.raises(NotificationException):
        service.send_email(payload)

def test_send_email_empty_body(mock_graph_service, mock_openai_service):
    service = NotificationService(mock_graph_service, mock_openai_service)
    payload = EmailPayload(to="test@test.com", subject="Sub", body=" ")
    with pytest.raises(NotificationException):
        service.send_email(payload)

def test_notification_result_model():
    from src.services.notification_services import NotificationResult
    from datetime import datetime
    res = NotificationResult(success=True, notification_type="Test", recipient="ceo@mock.com", timestamp=datetime.now())
    assert res.success is True
