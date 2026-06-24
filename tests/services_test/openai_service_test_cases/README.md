# OpenAI Service Test Cases

This directory contains the mocked unit tests for `OpenAIService`.

## Coverage Goals
This suite aims for >95% coverage simulating the various OpenAI failures, structures and logic paths without real API keys or spending real token credits.

## Test Components
- **Core**: Raw generation wrapper and token metrics logging.
- **JSON**: Prompt extraction via Pydantic/JSON loads.
- **Briefings**: High-level calendar payload formatting.
- **Priority**: Strategy and logic extraction.
- **Errors**: `tenacity` exponential backoff simulation on `RateLimitError` and `APIError`.

## Execution
Run:
```bash
uv run pytest tests/services_test/openai_service_test_cases -v --cov=src.services.openai_services
```
