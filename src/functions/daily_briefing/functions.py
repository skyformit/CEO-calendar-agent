import json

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


@bp.timer_trigger(
    schedule="0 0 7 * * *",
    arg_name="mytimer",
    run_on_startup=False,
    use_monitor=False,
)
def daily_briefing(
    mytimer: func.TimerRequest,
) -> None:
    """
    Daily Briefing Agent.

    Executes every day at 07:00 AM.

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
    Executive Summary
    """

    if mytimer.past_due:

        logger.warning(
            "Daily briefing timer is past due."
        )

    logger.info(
        "Starting daily briefing generation."
    )

    try:

        # ==========================================
        # Resolve Dependencies
        # ==========================================

        calendar_provider = (
            ServiceContainer
            .get_calendar_provider()
        )

        # ==========================================
        # Execute Workflow
        # ==========================================

        workflow = (
            CEOCalendarWorkflow(
                provider=calendar_provider
            )
        )

        result = workflow.run()

        briefing = result.briefing

        # ==========================================
        # Build Output
        # ==========================================

        output = {
            "briefing_date": str(
                briefing.briefing_date
            ),
            "meeting_count": (
                briefing.total_meetings
            ),
            "conflict_count": (
                briefing.conflict_count
            ),
            "summary": (
                briefing.summary
            ),
            "recommendations": (
                briefing.recommendations
            ),
            "responses": len(
                result.responses
            ),
            "priorities": len(
                result.priorities
            ),
            "resolutions": len(
                result.resolutions
            ),
        }

        logger.info(
            "Daily briefing generated successfully:\n%s",
            json.dumps(
                output,
                indent=2,
            ),
        )

        # ==========================================
        # Future Enhancements
        # ==========================================

        # Save briefing to storage
        # storage_service = (
        #     ServiceContainer
        #     .get_storage_service()
        # )
        #
        # storage_service.save_briefing(
        #     output
        # )

        # Send Teams notification
        # notification_service = (
        #     ServiceContainer
        #     .get_notification_service()
        # )
        #
        # notification_service.send_briefing(
        #     output
        # )

    except Exception:

        logger.exception(
            "Failed to generate daily briefing."
        )