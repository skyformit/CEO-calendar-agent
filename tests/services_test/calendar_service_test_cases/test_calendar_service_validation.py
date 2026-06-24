import pytest
from datetime import datetime
from src.models.meetings import Meeting
from pydantic import ValidationError

def test_meeting_model_missing_required():
    """Ensure Pydantic raises ValidationError when required fields are missing."""
    with pytest.raises(ValidationError):
        Meeting(
            event_id="123"
            # Missing start_time, end_time, organizer, subject
        )

def test_meeting_model_valid_minimum():
    """Ensure Meeting can be instantiated with minimum required fields."""
    m = Meeting(
        event_id="123",
        subject="Valid Subject",
        organizer="org@example.com",
        start_time=datetime.now(),
        end_time=datetime.now()
    )
    assert m.subject == "Valid Subject"
    assert m.event_id == "123"

def test_meeting_model_unsupported_fields_ignore():
    """Ensure we can pass fields and it handles validation properly."""
    m = Meeting(
        subject="Test",
        organizer="test@test.com",
        start_time=datetime.now(),
        end_time=datetime.now(),
        external_attendees=["a@b.com"],
        recurrence_pattern="daily",
        timezone="PST",
        source_system="Test",
        meeting_url="http://link",
        event_status="Confirmed"
    )
    assert m.external_attendees == ["a@b.com"]
    assert m.timezone == "PST"
