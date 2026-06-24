import pytest
from src.services.notification_services import NotificationService, NotificationResult
from datetime import datetime

def test_health_check_success(mock_graph_service, mock_openai_service):
    mock_graph_service.health_check.return_value = True
    mock_openai_service.health_check.return_value = True
    service = NotificationService(mock_graph_service, mock_openai_service)
    assert service.health_check() is True

def test_health_check_failure(mock_graph_service, mock_openai_service):
    mock_graph_service.health_check.return_value = False
    mock_openai_service.health_check.return_value = True
    service = NotificationService(mock_graph_service, mock_openai_service)
    assert service.health_check() is False

import logging

def test_notification_logging(mock_graph_service, mock_openai_service, caplog):
    caplog.set_level(logging.INFO)
    service = NotificationService(mock_graph_service, mock_openai_service)
    res = NotificationResult(success=True, notification_type="Email", recipient="test@test.com", timestamp=datetime.now())
    service.log_notification(res)
    assert "[AUDIT] notification type='Email' sent to='test@test.com'" in caplog.text

def test_notification_logging_error(mock_graph_service, mock_openai_service, caplog):
    service = NotificationService(mock_graph_service, mock_openai_service)
    res = NotificationResult(success=False, notification_type="Email", recipient="test@test.com", timestamp=datetime.now(), error="Fail")
    service.log_notification(res)
    assert "[AUDIT ERROR] notification type='Email' to='test@test.com' failed: Fail" in caplog.text

def test_teams_placeholder(mock_graph_service, mock_openai_service):
    service = NotificationService(mock_graph_service, mock_openai_service)
    with pytest.raises(NotImplementedError):
        service.send_teams_message()
