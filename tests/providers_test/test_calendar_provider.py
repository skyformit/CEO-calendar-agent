import pytest

from src.providers.calendar_provider import (
    CalendarProvider,
)


class DummyProvider(
    CalendarProvider
):

    def get_today_events(
        self,
    ):
        return []


def test_calendar_provider_contract():

    provider = (
        DummyProvider()
    )

    assert (
        provider.get_today_events()
        == []
    )