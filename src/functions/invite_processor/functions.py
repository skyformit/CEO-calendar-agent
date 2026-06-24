import json

import azure.functions as func

from src.config.container import ServiceContainer
from src.workflows.ceo_calendar_workflow import CEOCalendarWorkflow

bp = func.Blueprint()

logger = ServiceContainer.get_logger(__name__)


@bp.route(
    route="process-invite",
    methods=["POST"],
)
def process_invite(
    req: func.HttpRequest,
) -> func.HttpResponse:
    """
    Calendar Management Agent.

    Processes an incoming meeting invitation
    and returns:

    - Priority Score
    - Priority Level
    - Conflict Detection
    - Recommended Action
    """

    logger.info(
        "Processing incoming invitation."
    )

    try:
        req_body = req.get_json()

    except ValueError:

        return func.HttpResponse(
            body=json.dumps(
                {
                    "success": False,
                    "error": "Invalid JSON payload",
                }
            ),
            mimetype="application/json",
            status_code=400,
        )

    required_fields = [
        "meeting_id",
        "subject",
        "organizer",
        "start_time",
        "end_time",
    ]

    for field in required_fields:

        if not req_body.get(field):

            return func.HttpResponse(
                body=json.dumps(
                    {
                        "success": False,
                        "error": f"Missing required field: {field}",
                    }
                ),
                mimetype="application/json",
                status_code=400,
            )

    try:

        event_dict = {
            "id": req_body["meeting_id"],
            "subject": req_body["subject"],
            "organizer": req_body["organizer"],
            "start": req_body["start_time"],
            "end": req_body["end_time"],
            "meeting_type": req_body.get(
                "meeting_type",
                "INTERNAL",
            ),
            "requires_ceo": req_body.get(
                "requires_ceo",
                True,
            ),
            "is_protected": req_body.get(
                "is_protected",
                False,
            ),
            "is_recurring": req_body.get(
                "is_recurring",
                False,
            ),
            "external_attendees": req_body.get(
                "attendees",
                [],
            ),
        }

        meeting = CEOCalendarWorkflow.build_meeting(
            event_dict
        )

        priority_service = (
            ServiceContainer
            .get_priority_service()
        )

        priority_score = (
            priority_service
            .calculate_priority(
                meeting
            )
        )

        conflict_service = (
            ServiceContainer
            .get_conflict_service()
        )

        provider = (
            ServiceContainer
            .get_calendar_provider()
        )

        today_events = (
            provider.get_today_events()
        )

        existing_meetings = []

        for event in today_events:

            try:

                existing_meetings.append(
                    CEOCalendarWorkflow.build_meeting(
                        event
                    )
                )

            except Exception:

                logger.exception(
                    "Failed to build existing meeting."
                )

        all_meetings = (
            existing_meetings
            + [meeting]
        )

        conflicts = (
            conflict_service
            .detect_all_conflicts(
                all_meetings
            )
        )

        meeting_conflict = next(
            (
                conflict
                for conflict in conflicts
                if (
                    conflict.primary_meeting_id
                    == meeting.event_id
                )
                or (
                    conflict.conflicting_meeting_id
                    == meeting.event_id
                )
            ),
            None,
        )

        has_conflict = (
            meeting_conflict is not None
            and meeting_conflict.has_conflict
        )

        conflicting_meeting_id = None

        if meeting_conflict:

            if (
                meeting_conflict.primary_meeting_id
                == meeting.event_id
            ):
                conflicting_meeting_id = (
                    meeting_conflict.conflicting_meeting_id
                )
            else:
                conflicting_meeting_id = (
                    meeting_conflict.primary_meeting_id
                )

        decision_service = (
            ServiceContainer
            .get_decision_service()
        )

        response = (
            decision_service.evaluate(
                meeting=meeting,
                priority_score=priority_score,
                conflict_result=meeting_conflict,
                resolution_result=None,
                invitation_id=meeting.event_id,
            )
        )

        output = {
            "success": True,
            "meeting_id": meeting.event_id,
            "subject": meeting.subject,
            "priority_score": priority_score.score,
            "priority_level": (
                priority_score.priority_level
            ),
            "conflict_detected": has_conflict,
            "conflicting_meeting_id": (
                conflicting_meeting_id
            ),
            "recommended_action": (
                response.action
            ),
        }

        logger.info(
            f"Invite processed | "
            f"meeting_id={meeting.event_id} | "
            f"priority={priority_score.score} | "
            f"action={response.action}"
        )

        return func.HttpResponse(
            body=json.dumps(
                output,
                indent=2,
            ),
            mimetype="application/json",
            status_code=200,
        )

    except Exception as ex:

        logger.exception(
            "Error processing invitation."
        )

        return func.HttpResponse(
            body=json.dumps(
                {
                    "success": False,
                    "error": str(ex),
                }
            ),
            mimetype="application/json",
            status_code=500,
        )