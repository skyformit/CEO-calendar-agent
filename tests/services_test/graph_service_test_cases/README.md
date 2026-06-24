# Graph Service Test Cases

This directory contains the mocked unit tests for `GraphService`.

## Coverage Goals
This suite is designed to achieve >95% code coverage for the Graph API interaction logic without hitting the actual network or requiring valid credentials.

## Execution
Run the following to execute the test suite:
```bash
uv run pytest tests/services_test/graph_service_test_cases -v --cov=src.services.graph_services
```
