import pytest
from unittest.mock import MagicMock
from src.workflows.ceo_calendar_workflow import CEOCalendarWorkflow

def test_workflow_all_services_injected():
    """Test that all optional services are invoked if provided."""
    mock_provider = MagicMock()
    mock_provider.get_today_events.return_value = []
    
    mock_graph = MagicMock()
    mock_openai = MagicMock()
    mock_notification = MagicMock()
    
    workflow = CEOCalendarWorkflow(
        provider=mock_provider,
        graph_service=mock_graph,
        openai_service=mock_openai,
        notification_service=mock_notification
    )
    
    workflow.run()
    
    mock_provider.get_today_events.assert_called_once()
    mock_openai.generate_daily_briefing.assert_called_once()
    mock_notification.send_daily_briefing.assert_called_once()

def test_workflow_no_optional_services():
    """Test that the workflow completes without errors when optional services are omitted."""
    mock_provider = MagicMock()
    mock_provider.get_today_events.return_value = []
    
    workflow = CEOCalendarWorkflow(provider=mock_provider)
    
    # Should run without raising an AttributeError
    result = workflow.run()
    
    assert result is not None
    assert len(result.meetings) == 0
    assert len(result.conflicts) == 0

def test_workflow_empty_calendar():
    """Test workflow behavior when there are no events in the calendar."""
    mock_provider = MagicMock()
    mock_provider.get_today_events.return_value = []
    
    workflow = CEOCalendarWorkflow(provider=mock_provider)
    result = workflow.run()
    
    assert len(result.meetings) == 0
    assert len(result.responses) == 0
    assert len(result.priorities) == 0
    assert len(result.resolutions) == 0
    assert result.briefing is not None

def test_workflow_provider_exception_bubbles_up():
    """Test that if the provider raises an exception, the workflow propagates it."""
    mock_provider = MagicMock()
    mock_provider.get_today_events.side_effect = Exception("Graph API Timeout")
    
    workflow = CEOCalendarWorkflow(provider=mock_provider)
    
    with pytest.raises(Exception, match="Graph API Timeout"):
        workflow.run()
