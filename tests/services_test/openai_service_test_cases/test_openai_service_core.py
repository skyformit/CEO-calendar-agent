import pytest
from unittest.mock import MagicMock
from src.services.openai_services import OpenAIService, OpenAIException, ConfigurationError, OpenAIResponse, TokenUsage

def test_health_check_success(mock_openai_client, mocker):
    mock_response = MagicMock()
    mocker.patch.object(OpenAIService, "generate_text", return_value=mock_response)
    service = OpenAIService()
    assert service.health_check() is True

def test_health_check_failure(mock_openai_client, mocker):
    mocker.patch.object(OpenAIService, "generate_text", side_effect=Exception("Timeout"))
    service = OpenAIService()
    assert service.health_check() is False

def test_generate_text_success(mock_openai_client, mock_responses):
    mock_completion = MagicMock()
    mock_completion.choices[0].message.content = mock_responses["meeting_summary"]
    mock_completion.usage.prompt_tokens = 10
    mock_completion.usage.completion_tokens = 5
    mock_completion.usage.total_tokens = 15
    mock_openai_client.chat.completions.create.return_value = mock_completion
    
    service = OpenAIService()
    result = service.generate_text("Prompt")
    assert result.content == mock_responses["meeting_summary"]
    assert result.usage.prompt_tokens == 10

def test_generate_text_empty(mock_openai_client):
    mock_completion = MagicMock()
    mock_completion.choices[0].message.content = ""
    mock_openai_client.chat.completions.create.return_value = mock_completion
    
    service = OpenAIService()
    with pytest.raises(OpenAIException) as excinfo:
        service.generate_text("Prompt")
    assert "empty response" in str(excinfo.value)

def test_empty_prompt():
    service = OpenAIService()
    with pytest.raises(ValueError):
        service.generate_text("")

def test_none_prompt():
    service = OpenAIService()
    with pytest.raises(ValueError):
        service.generate_text(None)

def test_whitespace_prompt():
    service = OpenAIService()
    with pytest.raises(ValueError):
        service.generate_text("   ")

def test_max_token_limit():
    service = OpenAIService()
    with pytest.raises(ValueError):
        service.generate_text("Prompt", max_tokens=50000)

def test_missing_api_key(mocker):
    mock_settings = MagicMock()
    mock_settings.openai_api_key = "dummy-key"
    mocker.patch("src.services.openai_services.get_settings", return_value=mock_settings)
    with pytest.raises(ConfigurationError):
        OpenAIService()

def test_missing_endpoint(mocker):
    mock_settings = MagicMock()
    mock_settings.openai_api_key = "valid-key"
    mock_settings.openai_endpoint = "https://dummy.openai.azure.com/"
    mocker.patch("src.services.openai_services.get_settings", return_value=mock_settings)
    with pytest.raises(ConfigurationError):
        OpenAIService()

def test_missing_deployment(mocker):
    mock_settings = MagicMock()
    mock_settings.openai_api_key = "valid-key"
    mock_settings.openai_endpoint = "https://valid"
    mock_settings.openai_deployment_name = None
    mocker.patch("src.services.openai_services.get_settings", return_value=mock_settings)
    with pytest.raises(ConfigurationError):
        OpenAIService()
