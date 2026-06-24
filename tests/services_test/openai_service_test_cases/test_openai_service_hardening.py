import pytest
from src.services.openai_services import OpenAIService, ConfigurationError, TokenUsage, OpenAIResponse
from src.config.settings import get_settings
from openai import BadRequestError
from unittest.mock import MagicMock
import os
import json

def test_json_mode_fallback(mocker, monkeypatch):
    """Ensure JSON mode falls back to text mode on BadRequestError."""
    get_settings.cache_clear()
    monkeypatch.setenv("OPENAI_API_KEY", "valid-key")
    monkeypatch.setenv("OPENAI_ENDPOINT", "https://valid.openai.azure.com/")
    monkeypatch.setenv("OPENAI_DEPLOYMENT_NAME", "gpt-4")
    
    service = OpenAIService()
    
    def mock_generate_text(*args, **kwargs):
        if kwargs.get("response_format"):
            # Simulate Azure version error
            raise BadRequestError("response_format is not supported in this API version", response=MagicMock(), body={})
        return OpenAIResponse(content='{"fallback": true}', usage=TokenUsage(prompt_tokens=10, completion_tokens=5, total_tokens=15))
        
    mocker.patch.object(service, "generate_text", side_effect=mock_generate_text)
    
    result = service.generate_json("Test prompt", json_schema={"type": "object"})
    assert result == {"fallback": True}

def test_usage_tracking(mocker, monkeypatch):
    """Ensure usage token counts are correctly passed to OpenAIResponse."""
    get_settings.cache_clear()
    monkeypatch.setenv("OPENAI_API_KEY", "valid-key")
    monkeypatch.setenv("OPENAI_ENDPOINT", "https://valid.openai.azure.com/")
    monkeypatch.setenv("OPENAI_DEPLOYMENT_NAME", "gpt-4")
    
    service = OpenAIService()
    
    mock_response = MagicMock()
    mock_response.choices = [MagicMock()]
    mock_response.choices[0].message.content = "Response content"
    mock_response.usage.prompt_tokens = 50
    mock_response.usage.completion_tokens = 20
    mock_response.usage.total_tokens = 70
    
    mocker.patch.object(service.client.chat.completions, "create", return_value=mock_response)
    
    res = service.generate_text("Hello")
    assert res.usage.prompt_tokens == 50
    assert res.usage.completion_tokens == 20
    assert res.usage.total_tokens == 70
