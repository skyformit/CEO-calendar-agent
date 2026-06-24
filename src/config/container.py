"""
Dependency Injection Container.
"""

from src.config.settings import get_settings

from src.services.calendar_service import CalendarService

from src.providers.mock_calendar_provider import MockCalendarProvider
from src.providers.calendar.graph_calendar_provider import GraphCalendarProvider

from src.providers.scheduler.mock_scheduler_provider import MockSchedulerProvider
from src.providers.persona.mock_persona_provider import MockPersonaProvider
from src.providers.learning.mock_learning_provider import MockLearningProvider
from src.providers.teams.mock_teams_provider import MockTeamsProvider
from src.providers.teams.graph_teams_provider import GraphTeamsProvider
from src.providers.graph.mock_graph_provider import MockGraphProvider

from src.services.graph_services import GraphService

from src.services.priority_services import PriorityService
from src.services.conflict_services import ConflictService
from src.services.conflict_resolution_services import ConflictResolutionService
from src.services.decision_services import DecisionService
from src.services.briefing_services import BriefingService
from src.services.scheduler_service import SchedulerService
from src.services.persona_service import PersonaService
from src.services.learning_service import LearningService
from src.services.teams_service import TeamsService
from src.services.subscription_service import SubscriptionService
from src.services.calendar_notification_service import CalendarNotificationService
from src.providers.teams.graph_teams_provider import GraphTeamsProvider

from src.utils.logger import setup_logger

class ServiceContainer:
    """
    Lightweight dependency injection container.
    """
    _instances = {}

    @classmethod
    def get_logger(cls, name: str):
        return setup_logger(name)

    @classmethod
    def get_scheduler_service(cls):
        if "scheduler_service" not in cls._instances:
            provider = MockSchedulerProvider()
            cls._instances["scheduler_service"] = SchedulerService(provider)
        return cls._instances["scheduler_service"]

    @classmethod
    def get_persona_service(cls):
        if "persona_service" not in cls._instances:
            provider = MockPersonaProvider()
            cls._instances["persona_service"] = PersonaService(provider)
        return cls._instances["persona_service"]

    @classmethod
    def get_learning_service(cls):
        if "learning_service" not in cls._instances:
            provider = MockLearningProvider()
            cls._instances["learning_service"] = LearningService(provider)
        return cls._instances["learning_service"]

    @classmethod
    def get_teams_service(cls):
        if "teams_service" not in cls._instances:
            provider = MockTeamsProvider()
            cls._instances["teams_service"] = TeamsService(provider)
        return cls._instances["teams_service"]

    @classmethod
    def get_mock_graph_provider(cls):
        if "graph_provider" not in cls._instances:
            cls._instances["graph_provider"] = MockGraphProvider()
        return cls._instances["graph_provider"]

    @classmethod
    def get_subscription_service(cls):
        if "subscription_service" not in cls._instances:
            provider = cls.get_mock_graph_provider()
            cls._instances["subscription_service"] = SubscriptionService(provider)
        return cls._instances["subscription_service"]

    @classmethod
    def get_calendar_notification_service(cls):
        if "calendar_notification_service" not in cls._instances:
            provider = cls.get_mock_graph_provider()
            cls._instances["calendar_notification_service"] = CalendarNotificationService(provider)
        return cls._instances["calendar_notification_service"]

    @classmethod
    def get_priority_service(cls):
        return PriorityService

    @classmethod
    def get_conflict_service(cls):
        return ConflictService

    @classmethod
    def get_conflict_resolution_service(cls):
        return ConflictResolutionService

    @classmethod
    def get_decision_service(cls):
        return DecisionService

    @classmethod
    def get_briefing_service(cls):
        return BriefingService

    @classmethod
    def clear(cls):
        cls._instances.clear()

    @classmethod
    def get_graph_service(cls):

        if "graph_service" not in cls._instances:

            cls._instances["graph_service"] = (
                GraphService()
            )

        return cls._instances["graph_service"]
    
    
    @classmethod
    def get_calendar_provider(cls):

        if "calendar_provider" not in cls._instances:

            settings = get_settings()

            if settings.calendar_provider.lower() == "graph":

                cls._instances["calendar_provider"] = (
                    GraphCalendarProvider(
                        cls.get_graph_service()
                    )
                )

            else:

                cls._instances["calendar_provider"] = (
                    MockCalendarProvider()
                )

        return cls._instances["calendar_provider"]
    
    @classmethod
    def get_calendar_service(cls):

        if "calendar_service" not in cls._instances:

            cls._instances["calendar_service"] = (
                CalendarService()
            )

        return cls._instances["calendar_service"]