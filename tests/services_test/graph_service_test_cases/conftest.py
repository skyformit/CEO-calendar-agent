import pytest
from unittest.mock import MagicMock

@pytest.fixture(autouse=True)
def mock_settings(mocker):
    mock_settings = MagicMock()
    mock_settings.tenant_id = "test_tenant"
    mock_settings.client_id = "test_client"
    mock_settings.client_secret = "test_secret"
    mock_settings.ceo_email = "ceo@company.com"
    mock_settings.graph_base_url = "https://graph.microsoft.com/v1.0"
    mocker.patch("src.services.graph_services.get_settings", return_value=mock_settings)
