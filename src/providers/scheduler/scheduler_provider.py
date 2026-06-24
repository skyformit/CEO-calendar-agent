from abc import ABC, abstractmethod

class SchedulerProvider(ABC):
    
    @abstractmethod
    def accept_invite(self, event_id: str) -> dict:
        pass

    @abstractmethod
    def decline_invite(self, event_id: str) -> dict:
        pass

    @abstractmethod
    def tentative_invite(self, event_id: str) -> dict:
        pass

    @abstractmethod
    def cancel_event(self, event_id: str) -> dict:
        pass

    @abstractmethod
    def get_scheduler_report(self) -> dict:
        pass