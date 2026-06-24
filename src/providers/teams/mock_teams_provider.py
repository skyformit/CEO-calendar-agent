from src.providers.teams.teams_provider import (
    TeamsProvider,
)


class MockTeamsProvider(
    TeamsProvider,
):

    def send_briefing(
        self,
        briefing: dict | None = None,
    ) -> dict:

        return {
            "success": True,
            "channel": "CEO Leadership",
            "status": "SENT",
            "payload": briefing,
        }

    def send_decision_card(
        self,
        card_data: dict | None = None,
    ) -> dict:

        return {
            "success": True,
            "card_id": "CARD001",
            "status": "DELIVERED",
            "payload": card_data,
        }