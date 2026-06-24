from pydantic import ValidationError
import pytest

from src.models.conflict_result import (
    ConflictResult
)


def test_negative_overlap_minutes():

    with pytest.raises(
        ValidationError
    ):

        ConflictResult(
            has_conflict=True,
            primary_meeting_id="EVT001",
            overlap_minutes=-10
        )


def test_missing_primary_meeting_id():

    with pytest.raises(
        ValidationError
    ):

        ConflictResult(
            has_conflict=True,
            overlap_minutes=30
        )


def test_invalid_overlap_type():

    with pytest.raises(
        ValidationError
    ):

        ConflictResult(
            has_conflict=True,
            primary_meeting_id="EVT001",
            overlap_minutes="ABC"
        )