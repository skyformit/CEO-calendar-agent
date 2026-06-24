from src.providers.persona.persona_provider import PersonaProvider

class PersonaService:
    def __init__(self, provider: PersonaProvider):
        self.provider = provider

    def get_status(self) -> dict:
        return self.provider.get_status()

    def record_feedback(self, meeting_id: str, recommended_action: str, actual_action: str) -> dict:
        return self.provider.record_feedback(meeting_id, recommended_action, actual_action)

    def get_score(self) -> dict:
        return self.provider.get_score()
