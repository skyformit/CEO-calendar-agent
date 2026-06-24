"""
Calendar Provider Interface.

Defines the contract for all
calendar providers.
"""

from abc import ABC
from abc import abstractmethod


class CalendarProvider(
    ABC
):
    """
    Base calendar provider.
    """

    @abstractmethod
    def get_today_events(
        self,
    ) -> list[dict]:
        """
        Retrieve today's events.

        Returns:
            list[dict]
        """

        raise NotImplementedError