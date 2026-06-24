from src.providers.graph.graph_provider import GraphProvider

class CalendarNotificationService:
    def __init__(self, provider: GraphProvider):
        self.provider = provider

    def calendar_notification(self, event_id: str, change_type: str) -> dict:
        return self.provider.calendar_notification(event_id, change_type)
