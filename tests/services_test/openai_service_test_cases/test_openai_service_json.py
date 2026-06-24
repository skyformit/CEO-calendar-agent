import pytest
from unittest.mock import MagicMock
from src.services.openai_services import OpenAIService, OpenAIException, OpenAIResponse, TokenUsage
import json

def get_mock_response(content):
    return OpenAIResponse(content=content, usage=TokenUsage(prompt_tokens=10, completion_tokens=10, total_tokens=20))

def test_generate_json_success(mocker, mock_responses):
    mocker.patch.object(OpenAIService, "generate_text", return_value=get_mock_response(mock_responses["structured_json_response"]))
    service = OpenAIService()
    result = service.generate_json("Prompt")
    assert result == {"status": "success", "data": "mock data"}

def test_generate_json_invalid_response(mocker, mock_responses):
    mocker.patch.object(OpenAIService, "generate_text", return_value=get_mock_response(mock_responses["invalid_json_response"]))
    service = OpenAIService()
    with pytest.raises(OpenAIException) as excinfo:
        service.generate_json("Prompt")
    assert "Malformed JSON" in str(excinfo.value)

def test_generate_json_schema_validation(mocker, mock_responses):
    mocker.patch.object(OpenAIService, "generate_text", return_value=get_mock_response('```json\n' + mock_responses["structured_json_response"] + '\n```'))
    service = OpenAIService()
    result = service.generate_json("Prompt", json_schema={"type": "object", "properties": {"status": {"type": "string"}, "data": {"type": "string"}}})
    assert result == {"status": "success", "data": "mock data"}

def test_generate_json_empty_response(mocker):
    mocker.patch.object(OpenAIService, "generate_text", return_value=get_mock_response(""))
    service = OpenAIService()
    with pytest.raises(OpenAIException) as excinfo:
        service.generate_json("Prompt")
    assert "Malformed JSON" in str(excinfo.value)

def test_json_array_response(mocker):
    mocker.patch.object(OpenAIService, "generate_text", return_value=get_mock_response('["AI", "Funding"]'))
    service = OpenAIService()
    result = service.generate_json("Prompt", json_schema={"type": "array", "items": {"type": "string"}})
    assert result == ["AI", "Funding"]

def test_schema_validation_failure(mocker):
    mocker.patch.object(OpenAIService, "generate_text", return_value=get_mock_response('{"score": "banana"}'))
    service = OpenAIService()
    with pytest.raises(OpenAIException) as excinfo:
        service.generate_json("Prompt", json_schema={"type": "object", "properties": {"score": {"type": "integer"}}})
    assert "JSON Schema validation error" in str(excinfo.value)

def test_missing_required_fields(mocker):
    mocker.patch.object(OpenAIService, "generate_text", return_value=get_mock_response('{"score": 5}'))
    service = OpenAIService()
    with pytest.raises(OpenAIException) as excinfo:
        service.generate_json("Prompt", json_schema={"type": "object", "required": ["score", "priority"]})
    assert "JSON Schema validation error" in str(excinfo.value)

def test_invalid_schema(mocker):
    from jsonschema.exceptions import SchemaError
    mocker.patch.object(OpenAIService, "generate_text", return_value=get_mock_response('{"score": 5}'))
    service = OpenAIService()
    with pytest.raises(SchemaError):
        service.generate_json("Prompt", json_schema={"type": "invalid_type"})
