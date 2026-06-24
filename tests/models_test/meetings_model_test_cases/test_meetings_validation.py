from datetime import datetime

import pytest
from pydantic import ValidationError

from src.models.meetings import Meeting


def test_invalid_priority_score():

    with pytest.raises(ValidationError):

        Meeting(
            subject="Board Meeting",
            organizer="ceo@company.com",
            start_time=datetime.now(),
            end_time=datetime.now(),
            priority_score=150
        )


def test_missing_subject():

    with pytest.raises(ValidationError):

        Meeting(
            organizer="ceo@company.com",
            start_time=datetime.now(),
            end_time=datetime.now()
        )


def test_missing_organizer():

    with pytest.raises(ValidationError):

        Meeting(
            subject="Board Meeting",
            start_time=datetime.now(),
            end_time=datetime.now()
        )


def test_missing_start_time():

    with pytest.raises(ValidationError):

        Meeting(
            subject="Board Meeting",
            organizer="ceo@company.com",
            end_time=datetime.now()
        )


def test_missing_end_time():

    with pytest.raises(ValidationError):

        Meeting(
            subject="Board Meeting",
            organizer="ceo@company.com",
            start_time=datetime.now()
        )