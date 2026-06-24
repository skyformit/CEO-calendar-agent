from src.config.container import ServiceContainer

from src.services.priority_services import PriorityService
from src.services.conflict_services import ConflictService
from src.services.decision_services import DecisionService
from src.services.briefing_services import BriefingService


class DailyBriefingWorkflow:

    def run(self):

        provider = ServiceContainer.get_calendar_provider()

        raw_events = provider.get_today_events()

        meetings = ServiceContainer.get_calendar_service().parse_events(
            raw_events
        )

        priority_service = PriorityService()

        priority_scores = [
            priority_service.calculate_priority(meeting)
            for meeting in meetings
        ]

        conflict_service = ConflictService()

        conflicts = conflict_service.detect_all_conflicts(
            meetings
        )

        responses = []

        for meeting, score in zip(
            meetings,
            priority_scores,
        ):

            conflict = next(
                (
                    c
                    for c in conflicts
                    if c.primary_meeting_id == meeting.event_id
                ),
                None,
            )

            response = DecisionService.evaluate(
                meeting=meeting,
                priority_score=score,
                conflict_result=conflict,
            )

            responses.append(
                response
            )

        briefing = BriefingService.generate_briefing(
            meetings=meetings,
            responses=responses,
            conflicts=conflicts,
        )

        for meeting, score in zip(meetings, priority_scores):

            print(
                f"{meeting.subject} | "
                f"{meeting.meeting_type} | "
                f"{score.score} | "
                f"{score.priority_level}"
            )

        return briefing