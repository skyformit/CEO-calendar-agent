from abc import ABC, abstractmethod

class GraphProvider(ABC):
    @abstractmethod
    def create_subscription(self) -> dict:
        pass

    @abstractmethod
    def calendar_notification(self, event_id: str, change_type: str) -> dict:
        pass
