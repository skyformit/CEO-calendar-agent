from abc import ABC, abstractmethod


class TeamsProvider(ABC):

    @abstractmethod
    def send_briefing(
        self,
        briefing: dict | None = None,
    ) -> dict:
        pass

    @abstractmethod
    def send_decision_card(
        self,
        card_data: dict | None = None,
    ) -> dict:
        pass