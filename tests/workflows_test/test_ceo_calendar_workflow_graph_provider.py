from unittest.mock import MagicMock
from src.workflows.ceo_calendar_workflow import CEOCalendarWorkflow

def test_workflow_graph_provider_integration():
    mock_graph_provider = MagicMock()
    mock_graph_provider.get_today_events.return_value = []
    
    workflow = CEOCalendarWorkflow(
        provider=mock_graph_provider
    )
    
    workflow.run()
    
    mock_graph_provider.get_today_events.assert_called_once()
