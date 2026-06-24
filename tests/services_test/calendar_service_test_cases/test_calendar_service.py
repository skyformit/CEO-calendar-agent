import pytest
import json
import os
from datetime import datetime, timezone
from src.services.calendar_service import CalendarService
from src.models.meetings import Meeting

@pytest.fixture
def mock_events():
    dir_path = os.path.dirname(os.path.realpath(__file__))
    file_path = os.path.join(dir_path, "mock_calendar_events.json")
    with open(file_path, "r") as f:
        return json.load(f)

def test_parse_empty_events():
    assert CalendarService.parse_events([]) == []

def test_parse_single_event(mock_events):
    event = mock_events[0]
    result = CalendarService.parse_events([event])
    assert len(result) == 1
    assert result[0].event_id == "event_1"

def test_parse_multiple_events(mock_events):
    # Pass first 4 valid events
    result = CalendarService.parse_events(mock_events[:4])
    assert len(result) == 4

def test_missing_subject(mock_events):
    # event_10 missing subject
    event = next(e for e in mock_events if e["id"] == "event_10")
    result = CalendarService.parse_events([event])
    assert result[0].subject == "No Subject"

def test_missing_organizer(mock_events):
    # event_16
    event = next(e for e in mock_events if e["id"] == "event_16")
    result = CalendarService.parse_events([event])
    assert result[0].organizer == ""
    assert result[0].organizer_name is None

def test_missing_attendees(mock_events):
    # event_12
    event = next(e for e in mock_events if e["id"] == "event_12")
    result = CalendarService.parse_events([event])
    assert result[0].attendees == []
    assert result[0].external_attendees == []

def test_missing_location(mock_events):
    # event_11
    event = next(e for e in mock_events if e["id"] == "event_11")
    result = CalendarService.parse_events([event])
    assert result[0].location is None

def test_missing_start_time(mock_events):
    # event_17
    event = next(e for e in mock_events if e["id"] == "event_17")
    result = CalendarService.parse_events([event])
    assert len(result) == 0  # Should be skipped

def test_missing_end_time(mock_events):
    # event_18
    event = next(e for e in mock_events if e["id"] == "event_18")
    result = CalendarService.parse_events([event])
    assert len(result) == 0  # Should be skipped

def test_external_attendee_detection(mock_events):
    # event_3 (External vendor)
    event = next(e for e in mock_events if e["id"] == "event_3")
    result = CalendarService.parse_events([event])
    assert "vendor@external.com" in result[0].external_attendees

def test_internal_attendee_detection(mock_events):
    # event_1
    event = next(e for e in mock_events if e["id"] == "event_1")
    result = CalendarService.parse_events([event])
    assert "cto@example.com" in result[0].attendees
    assert len(result[0].external_attendees) == 0

def test_recurring_event(mock_events):
    # event_5, 6, 7
    for eid in ["event_5", "event_6", "event_7"]:
        event = next(e for e in mock_events if e["id"] == eid)
        result = CalendarService.parse_events([event])
        assert result[0].is_recurring is True

def test_cancelled_event(mock_events):
    # event_8
    event = next(e for e in mock_events if e["id"] == "event_8")
    result = CalendarService.parse_events([event])
    assert result[0].event_status == "Cancelled"

def test_draft_event(mock_events):
    # event_9
    event = next(e for e in mock_events if e["id"] == "event_9")
    result = CalendarService.parse_events([event])
    assert result[0].event_status == "Draft"

def test_online_meeting_url(mock_events):
    # event_19
    event = next(e for e in mock_events if e["id"] == "event_19")
    result = CalendarService.parse_events([event])
    assert result[0].meeting_link == "https://teams.microsoft.com/l/meetup-join/456"

def test_join_url(mock_events):
    # event_20
    event = next(e for e in mock_events if e["id"] == "event_20")
    result = CalendarService.parse_events([event])
    assert result[0].meeting_link == "https://teams.microsoft.com/l/meetup-join/789"

def test_timezone_parsing(mock_events):
    # event_2 with "Z"
    event = next(e for e in mock_events if e["id"] == "event_2")
    result = CalendarService.parse_events([event])
    # Expect datetime timezone to be UTC
    assert result[0].start_time.tzinfo == timezone.utc

def test_invalid_event_skipped(mock_events):
    # Pass valid (event_1) and invalid (event_17)
    valid = next(e for e in mock_events if e["id"] == "event_1")
    invalid = next(e for e in mock_events if e["id"] == "event_17")
    
    result = CalendarService.parse_events([valid, invalid])
    assert len(result) == 1
    assert result[0].event_id == "event_1"

def test_event_status_mapping(mock_events):
    event = next(e for e in mock_events if e["id"] == "event_1")
    result = CalendarService.parse_events([event])
    assert result[0].event_status == "Confirmed"  # default

def test_response_status_mapping(mock_events):
    event = next(e for e in mock_events if e["id"] == "event_4") # accepted
    result = CalendarService.parse_events([event])
    assert result[0].response_status == "Accepted"

def test_meeting_model_compatibility(mock_events):
    # If the parsing correctly outputs a Meeting object without throwing pydantic errors
    event = mock_events[0]
    result = CalendarService.parse_events([event])
    assert isinstance(result[0], Meeting)
