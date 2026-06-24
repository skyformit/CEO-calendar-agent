from unittest.mock import MagicMock
from src.workflows.ceo_calendar_workflow import CEOCalendarWorkflow

def test_workflow_notifications_integration():
    mock_provider = MagicMock()
    mock_provider.get_today_events.return_value = []
    
    mock_notification = MagicMock()
    
    workflow = CEOCalendarWorkflow(
        provider=mock_provider,
        notification_service=mock_notification
    )
    
    workflow.run()
    
    mock_notification.send_daily_briefing.assert_called_once()
