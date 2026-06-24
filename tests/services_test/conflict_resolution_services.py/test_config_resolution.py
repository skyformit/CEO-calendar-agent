import pytest

from src.services.conflict_resolution_services import (
    ConflictResolutionService,
)


def test_resolve_empty_inputs():

    with pytest.raises(
        ValueError
    ):

        ConflictResolutionService.resolve(
            meetings=[],
            priority_scores=[],
        )