from datetime import datetime

from src.providers.scheduler.scheduler_provider import (
    SchedulerProvider,
)


class MockSchedulerProvider(
    SchedulerProvider,
):

    def __init__(self):

        self.events = {}

        self.accepted_count = 0
        self.declined_count = 0
        self.tentative_count = 0
        self.cancelled_count = 0

    # ==========================================
    # Accept
    # ==========================================

    def accept_invite(
        self,
        event_id: str,
    ) -> dict:

        self.events[event_id] = {
            "status": "ACCEPTED",
            "timestamp": datetime.utcnow().isoformat(),
            "decision_source": "AI",
        }

        self.accepted_count += 1

        return {
            "success": True,
            "event_id": event_id,
            "action": "ACCEPTED",
            "status": "SUCCESS",
        }

    # ==========================================
    # Decline
    # ==========================================

    def decline_invite(
        self,
        event_id: str,
    ) -> dict:

        self.events[event_id] = {
            "status": "DECLINED",
            "timestamp": datetime.utcnow().isoformat(),
            "decision_source": "AI",
        }

        self.declined_count += 1

        return {
            "success": True,
            "event_id": event_id,
            "action": "DECLINED",
            "status": "SUCCESS",
        }

    # ==========================================
    # Tentative
    # ==========================================

    def tentative_invite(
        self,
        event_id: str,
    ) -> dict:

        self.events[event_id] = {
            "status": "TENTATIVE",
            "timestamp": datetime.utcnow().isoformat(),
            "decision_source": "AI",
        }

        self.tentative_count += 1

        return {
            "success": True,
            "event_id": event_id,
            "action": "TENTATIVE",
            "status": "SUCCESS",
        }

    # ==========================================
    # Cancel
    # ==========================================

    def cancel_event(
        self,
        event_id: str,
    ) -> dict:

        self.events[event_id] = {
            "status": "CANCELLED",
            "timestamp": datetime.utcnow().isoformat(),
            "decision_source": "AI",
        }

        self.cancelled_count += 1

        return {
            "success": True,
            "event_id": event_id,
            "action": "CANCELLED",
            "status": "SUCCESS",
        }

    # ==========================================
    # Scheduler Report
    # ==========================================

    def get_scheduler_report(
        self,
    ) -> dict:

        return {
            "success": True,
            "accepted":
                self.accepted_count,
            "declined":
                self.declined_count,
            "tentative":
                self.tentative_count,
            "cancelled":
                self.cancelled_count,
            "tracked_events":
                len(self.events),
            "events":
                self.events,
        }