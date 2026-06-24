# Calendar Service Test Cases

This directory contains the unit tests and mock data for `CalendarService`.

## Coverage Goals
This suite is designed to achieve >95% code coverage for the calendar parsing logic.

## Files
- `mock_calendar_events.json`: Contains 20 realistic Microsoft Graph event payloads covering diverse edge cases.
- `test_calendar_service.py`: Contains 21 specific unit tests matching parsing requirements.
- `test_calendar_service_validation.py`: Tests `Meeting` model validation to guarantee robust data handling.

## Execution
Run the following to execute the test suite with coverage reporting:
```bash
uv run pytest tests/services_test/calendar_service_test_cases/ --cov=src.services.calendar_service
```
