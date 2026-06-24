from src.providers.scheduler.scheduler_provider import SchedulerProvider

class SchedulerService:
    def __init__(self, provider: SchedulerProvider):
        self.provider = provider

    def accept_invite(self, event_id: str) -> dict:
        return self.provider.accept_invite(event_id)

    def decline_invite(self, event_id: str) -> dict:
        return self.provider.decline_invite(event_id)

    def tentative_invite(self, event_id: str) -> dict:
        return self.provider.tentative_invite(event_id)

    def cancel_event(self, event_id: str) -> dict:
        return self.provider.cancel_event(event_id)
    
    def get_scheduler_report(self) -> dict:
        return self.provider.get_scheduler_report()
