from abc import ABC, abstractmethod

class PersonaProvider(ABC):
    @abstractmethod
    def get_status(self) -> dict:
        pass

    @abstractmethod
    def record_feedback(self, meeting_id: str, recommended_action: str, actual_action: str) -> dict:
        pass

    @abstractmethod
    def get_score(self) -> dict:
        pass
