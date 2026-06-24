import pytest
from src.services.notification_services import NotificationService
from src.services.openai_services import BriefingResponse

def test_send_daily_briefing(mock_graph_service, mock_openai_service, mock_meeting):
    mock_openai_service.generate_daily_briefing.return_value = BriefingResponse(
        overview="All good",
        summaries=["Sum"],
        conflicts=["Conf"],
        reminders=["Rem"]
    )
    service = NotificationService(mock_graph_service, mock_openai_service)
    res = service.send_daily_briefing([mock_meeting])
    assert res.success is True
    assert res.recipient == "ceo@mock.com"
    # assert the payload passed to graph service
    graph_call_args = mock_graph_service._make_request.call_args[1]["json"]
    body = graph_call_args["message"]["body"]["content"]
    assert "All good" in body
    assert "Sum" in body
    assert "Conf" in body
    assert "Rem" in body

def test_send_daily_briefing_empty_schedule(mock_graph_service, mock_openai_service):
    mock_openai_service.generate_daily_briefing.return_value = BriefingResponse(
        overview="No meetings",
        summaries=[],
        conflicts=[],
        reminders=[]
    )
    service = NotificationService(mock_graph_service, mock_openai_service)
    res = service.send_daily_briefing([])
    assert res.success is True
    assert res.recipient == "ceo@mock.com"

def test_send_daily_briefing_multiple_meetings(mock_graph_service, mock_openai_service, mock_meeting):
    mock_openai_service.generate_daily_briefing.return_value = BriefingResponse(
        overview="Busy",
        summaries=["1", "2"],
        conflicts=[],
        reminders=[]
    )
    service = NotificationService(mock_graph_service, mock_openai_service)
    res = service.send_daily_briefing([mock_meeting, mock_meeting])
    assert res.success is True
