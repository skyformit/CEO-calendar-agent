from src.providers.teams.teams_provider import TeamsProvider

class TeamsService:
    def __init__(self, provider: TeamsProvider):
        self.provider = provider

    def send_briefing(self) -> dict:
        return self.provider.send_briefing()

    def send_decision_card(self) -> dict:
        return self.provider.send_decision_card()
