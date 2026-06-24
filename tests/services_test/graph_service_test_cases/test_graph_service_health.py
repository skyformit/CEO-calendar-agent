import pytest
from src.services.graph_services import GraphService

def test_health_check_success(mocker):
    mocker.patch.object(GraphService, "get_user", return_value={"displayName": "CEO User"})
    service = GraphService()
    result = service.health_check()
    assert result is True

def test_health_check_failure(mocker):
    mocker.patch.object(GraphService, "get_user", side_effect=Exception("API Down"))
    service = GraphService()
    result = service.health_check()
    assert result is False
