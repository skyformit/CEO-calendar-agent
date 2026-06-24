from unittest.mock import MagicMock
from src.workflows.ceo_calendar_workflow import CEOCalendarWorkflow

def test_workflow_openai_integration():
    mock_provider = MagicMock()
    mock_provider.get_today_events.return_value = []
    
    mock_openai = MagicMock()
    
    workflow = CEOCalendarWorkflow(
        provider=mock_provider,
        openai_service=mock_openai
    )
    
    workflow.run()
    
    mock_openai.generate_daily_briefing.assert_called_once()
