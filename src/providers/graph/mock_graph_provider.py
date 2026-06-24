from src.providers.graph.graph_provider import GraphProvider

class MockGraphProvider(GraphProvider):
    def __init__(self):
        self.subscriptions = {}

    def create_subscription(self) -> dict:
        sub_id = "SUB123"
        self.subscriptions[sub_id] = "ACTIVE"
        return {
            "subscription_id": sub_id,
            "status": "ACTIVE"
        }

    def calendar_notification(self, event_id: str, change_type: str) -> dict:
        # In a real scenario, this might trigger the CEOCalendarWorkflow
        return {
            "processed": True,
            "event_id": event_id
        }
