"""
CEO Calendar Workflow.

Orchestrates the complete
CEO Calendar Agent pipeline.

Flow:

Calendar Provider
        ↓
Meeting Builder
        ↓
Conflict Detection
        ↓
Priority Calculation
        ↓
Conflict Resolution
        ↓
Decision Generation
        ↓
Briefing Generation

✓ Calendar Provider
✓ Conflict Service
✓ Priority Service
✓ Conflict Resolution Service
✓ Decision Service
✓ Briefing Service

Future:
□ OpenAI Service
□ Notification Service
□ Graph Response Service
"""

import logging

import time

from src.services.meeting_mapper import (
    MeetingMapper,
)
from src.models.meetings import (
    Meeting,
)

from src.models.workflow_results import (
    WorkflowResult,
)

from src.providers.calendar_provider import (
    CalendarProvider,
)

from src.services.conflict_services import (
    ConflictService,
)

from src.services.priority_services import (
    PriorityService,
)

from src.services.conflict_resolution_services import (
    ConflictResolutionService,
)

from src.services.decision_services import (
    DecisionService,
)

from src.services.briefing_services import (
    BriefingService,
)

from src.config.settings import(
    get_settings
)

logger = logging.getLogger(__name__)

class CEOCalendarWorkflow:
    """
    Main workflow orchestrator.
    """

    def __init__(
        self,
        provider: CalendarProvider,
        graph_service=None,
        openai_service=None,
        notification_service=None,
    ) -> None:

        self.provider = provider
        self.graph_service = graph_service
        self.openai_service = openai_service
        self.notification_service = notification_service

    # ==================================================
    # Meeting Builder
    # ==================================================

    @staticmethod
    def build_meeting(
        event: dict,
    ) -> Meeting:

        return (
            MeetingMapper
            .from_graph_event(
                event
            )
        )

    # ==================================================
    # Workflow Execution
    # ==================================================

    def run(
        self,
    ) -> WorkflowResult:

        logger.info(
            "CEO CALENDAR WORKFLOW"
        )
        

        # ==============================================
        # STEP 1
        # ==============================================

        logger.info(
            "STEP 1: RETRIEVE EVENTS"
        )

        start_time = time.time()
        raw_events = self.provider.get_today_events()

        events = [
            event
            for event in raw_events
            if not event.get("isCancelled", False)
        ]

        logger.info(
            "Graph Events: %s | Active Events: %s",
            len(raw_events),
            len(events),
        )

        print(
            f"Graph Time: "
            f"{time.time() - start_time:.2f}s"
        )

        meetings = []

        for event in events:

            try:

                meetings.append(
                    self.build_meeting(
                        event
                    )
                )

            except Exception:

                logger.exception(
                    "Failed to build meeting "
                    "from event: %s",
                    event,
                )

        logger.info(
            "Meetings Retrieved : %s",
            len(meetings)
        )

        # ==============================================
        # STEP 2
        # ==============================================

        logger.info(
            "STEP 2: CONFLICT DETECTION"
        )

        conflicts = (
            ConflictService
            .detect_all_conflicts(
                meetings
            )
        )

        logger.info(
            "Conflicts Found : %s",
            len(conflicts)
        )

        conflict_meeting_ids = set()

        for conflict in conflicts:

            conflict_meeting_ids.add(
                conflict.primary_meeting_id
            )

            if (
                conflict
                .conflicting_meeting_id
            ):
                conflict_meeting_ids.add(
                    conflict
                    .conflicting_meeting_id
                )

        for meeting in meetings:

            if (
                meeting.event_id
                in conflict_meeting_ids
            ):
                meeting.has_conflict = True

        # ==============================================
        # STEP 3
        # ==============================================

        logger.info(
            "STEP 3: PRIORITY ENGINE"
        )

        priorities = []

        for meeting in meetings:

            priority = (
                PriorityService
                .calculate_priority(
                    meeting
                )
            )

            priorities.append(
                priority
            )

            logger.info(
            "%s -> %s",
            meeting.subject,
            priority.score,
            )

        # ==============================================
        # STEP 4
        # ==============================================

        logger.info(
            "STEP 4: CONFLICT RESOLUTION"
        )

        resolutions = []

        if conflicts:

            resolution = (
                ConflictResolutionService
                .resolve(
                    meetings=meetings,
                    priority_scores=priorities,
                )
            )

            resolutions.append(
                resolution
            )

            logger.info(
                "Winning Meeting : %s",
                resolution.winning_meeting_id
            )

        else:

            logger.info(
                "No conflicts to resolve."
            )

        # ==============================================
        # STEP 5
        # ==============================================

        logger.info(
            "STEP 5: DECISION ENGINE"
        )

        responses = []

        resolution_result = (
            resolutions[0]
            if resolutions
            else None
        )

        conflict_lookup = {
            conflict.primary_meeting_id:
            conflict
            for conflict in conflicts
        }

        for meeting, priority in zip(
            meetings,
            priorities,
        ):

            conflict_result = (
                conflict_lookup.get(
                    meeting.event_id
                )
            )

            response = (
                DecisionService
                .evaluate(
                    meeting=meeting,
                    priority_score=priority,
                    conflict_result=
                        conflict_result,
                    resolution_result=
                        resolution_result,
                    invitation_id=
                        meeting.event_id,
                )
            )

            responses.append(
                response
            )

            logger.info(
                "%s -> %s",
                meeting.subject,
                response.action,
            )

        # ==============================================
        # STEP 5A: AUTO RESPONSE
        # ==============================================

        logger.info(
            "STEP 5A: AUTO RESPONSE"
        )

        settings = get_settings()

        if (
            self.graph_service
            and settings.auto_respond_enabled
        ):

            logger.info(
                "AUTO RESPONSE ENABLED"
            )

            for response in responses:

                try:

                    logger.info(
                        "Processing response"
                    )

                    logger.info(
                        "Invitation ID: %s",
                        response.invitation_id,
                    )

                    logger.info(
                        "Action: %s",
                        response.action,
                    )

                    action = (
                        response.action
                        .lower()
                        .strip()
                    )

                    if action == "accept":

                        self.graph_service.accept_meeting(
                            event_id=response.invitation_id,
                            comment=response.decision_reason,
                        )

                        response.status = "Completed"

                        for meeting in meetings:

                            if (
                                meeting.event_id
                                == response.invitation_id
                            ):

                                meeting.status = "Accepted"
                                meeting.response_status = "Accepted"
                                break

                    elif action == "decline":

                        self.graph_service.decline_meeting(
                            event_id=response.invitation_id,
                            comment=response.decision_reason,
                        )

                        response.status = (
                            "Completed"
                        )

                        logger.info(
                            "Meeting Declined"
                        )

                    elif action == "tentative":

                        self.graph_service.tentative_meeting(
                            event_id=response.invitation_id,
                            comment=response.decision_reason,
                        )

                        response.status = (
                            "Completed"
                        )

                        logger.info(
                            "Meeting Tentative"
                        )

                    else:

                        logger.warning(
                            "Unknown action: %s",
                            response.action,
                        )

                except Exception as ex:

                    print("\n" + "=" * 80)
                    print("GRAPH ERROR")
                    print("=" * 80)
                    print(type(ex))
                    print(str(ex))

                    logger.exception(
                        "Failed to send Graph response"
                    )

                    response.status = "Failed"

        else:

            logger.info(
                "AUTO RESPONSE DISABLED"
            )            

        # ==============================================
        # STEP 6
        # ==============================================

        logger.info(
            "STEP 6: EXECUTIVE BRIEFING"
        )

        briefing = (
            BriefingService
            .generate_briefing(
                meetings=meetings,
                responses=responses,
                conflicts=conflicts,
            )
        )

        logger.info(
            briefing.summary
        )

        # ==============================================
        # FUTURE OPENAI
        # ==============================================

        if self.openai_service:

            logger.info(
                "STEP 7: OPENAI BRIEFING GENERATION"
            )

            try:

                self.openai_service.generate_daily_briefing(
                    meetings
                )

            except Exception:

                logger.exception(
                    "OpenAI briefing generation failed"
                )

        # ==============================================
        # FUTURE NOTIFICATIONS
        # ==============================================

        if self.notification_service:

            logger.info(
                "STEP 8: NOTIFICATION DELIVERY"
            )

            try:

                self.notification_service.send_daily_briefing(
                    meetings
                )

            except Exception:

                logger.exception(
                    "Notification delivery failed"
                )

        logger.info(
            "Workflow Completed"
        )

        return WorkflowResult(
            meetings=meetings,
            conflicts=conflicts,
            priorities=priorities,
            resolutions=resolutions,
            responses=responses,
            briefing=briefing,
        )