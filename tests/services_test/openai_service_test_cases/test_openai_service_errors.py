import pytest
from unittest.mock import MagicMock
from src.services.openai_services import OpenAIService, OpenAIException
from openai import APIError, APIConnectionError, RateLimitError, APITimeoutError
import httpx

def test_generate_text_timeout(mock_openai_client):
    mock_openai_client.chat.completions.create.side_effect = APITimeoutError(MagicMock())
    service = OpenAIService()
    with pytest.raises(APITimeoutError):
        service.generate_text("Prompt")

def test_authentication_error(mock_openai_client):
    request = httpx.Request("POST", "https://test")
    mock_openai_client.chat.completions.create.side_effect = APIError("Auth failed", request=request, body=None)
    service = OpenAIService()
    with pytest.raises(APIError):
        service.generate_text("Prompt")

def test_rate_limit(mock_openai_client):
    request = httpx.Request("POST", "https://test")
    response = httpx.Response(429, request=request)
    mock_openai_client.chat.completions.create.side_effect = RateLimitError("Rate limit", response=response, body=None)
    service = OpenAIService()
    with pytest.raises(RateLimitError):
        service.generate_text("Prompt")

def test_server_error(mock_openai_client):
    request = httpx.Request("POST", "https://test")
    response = httpx.Response(500, request=request)
    mock_openai_client.chat.completions.create.side_effect = APIError("500 Internal Server Error", request=request, body=None)
    service = OpenAIService()
    with pytest.raises(APIError):
        service.generate_text("Prompt")
