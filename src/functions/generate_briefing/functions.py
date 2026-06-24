import json
from datetime import datetime

import azure.functions as func

from src.config.container import (
    ServiceContainer,
)

from src.workflows.ceo_calendar_workflow import (
    CEOCalendarWorkflow,
)

bp = func.Blueprint()

logger = ServiceContainer.get_logger(
    __name__
)


@bp.route(
    route="generate-briefing",
    methods=["GET"],
)
def generate_briefing(
    req: func.HttpRequest,
) -> func.HttpResponse:
    """
    Generate CEO Daily Briefing.

    Flow:

    Calendar Provider
            ↓
    Workflow
            ↓
    Conflict Detection
            ↓
    Priority Engine
            ↓
    Decision Engine
            ↓
    Briefing Service
            ↓
    JSON Response
    """

    logger.info(
        "Manual briefing generation requested."
    )

    try:

        # =====================================================
        # Resolve Dependencies
        # =====================================================

        calendar_provider = (
            ServiceContainer
            .get_calendar_provider()
        )

        # =====================================================
        # Execute Workflow
        # =====================================================

        workflow = (
            CEOCalendarWorkflow(
                provider=calendar_provider
            )
        )

        result = workflow.run()

        briefing = (
            result.briefing
        )

        # =====================================================
        # Priority Lookup
        # =====================================================

        priority_lookup = {

            priority.meeting_id: {

                "score":
                    priority.score,

                "priority_level":
                    priority.priority_level,

            }

            for priority
            in result.priorities
        }

        # =====================================================
        # Meeting Details
        # =====================================================

        meeting_details = []

        for meeting in result.meetings:

            meeting_details.append(

                {

                    "id":
                        meeting.event_id,

                    "subject":
                        meeting.subject,

                    "organizer":
                        meeting.organizer,

                    "start":
                        (
                            meeting.start_time.isoformat()
                            if meeting.start_time
                            else None
                        ),

                    "end":
                        (
                            meeting.end_time.isoformat()
                            if meeting.end_time
                            else None
                        ),

                    "meeting_type":
                        meeting.meeting_type,

                    "requires_ceo":
                        meeting.requires_ceo,

                    "is_protected":
                        meeting.is_protected,

                    "is_recurring":
                        meeting.is_recurring,

                    "has_conflict":
                        meeting.has_conflict,

                    "priority_score":
                        (
                            priority_lookup
                            .get(
                                meeting.event_id,
                                {},
                            )
                            .get(
                                "score"
                            )
                        ),

                    "priority_level":
                        (
                            priority_lookup
                            .get(
                                meeting.event_id,
                                {},
                            )
                            .get(
                                "priority_level"
                            )
                        ),
                }
            )

        # =====================================================
        # Priorities
        # =====================================================

        priority_details = [

            priority.model_dump(
                mode="json"
            )

            for priority
            in result.priorities
        ]

        # =====================================================
        # Responses
        # =====================================================

        response_details = [

            response.model_dump(
                mode="json"
            )

            for response
            in result.responses
        ]

        # =====================================================
        # Conflicts
        # =====================================================

        conflict_details = [

            conflict.model_dump(
                mode="json"
            )

            for conflict
            in result.conflicts
        ]

        # =====================================================
        # Resolutions
        # =====================================================

        resolution_details = [

            resolution.model_dump(
                mode="json"
            )

            for resolution
            in result.resolutions
        ]

        # =====================================================
        # Response Payload
        # =====================================================

        output = {

            "success": True,

            "generated_by":
                "CEOCalendarWorkflow",

            "generated_at":
                datetime.utcnow().isoformat(),

            "briefing":
                briefing.model_dump(
                    mode="json"
                ),

            "meetings":
                meeting_details,

            "priorities":
                priority_details,

            "responses":
                response_details,

            "conflicts":
                conflict_details,

            "resolutions":
                resolution_details,
        }

        return func.HttpResponse(

            json.dumps(
                output,
                indent=4,
            ),

            status_code=200,

            mimetype="application/json",
        )

    except Exception as ex:

        logger.exception(
            "Briefing generation failed."
        )

        return func.HttpResponse(

            json.dumps(
                {
                    "success": False,
                    "error": str(ex),
                }
            ),

            status_code=500,

            mimetype="application/json",
        )