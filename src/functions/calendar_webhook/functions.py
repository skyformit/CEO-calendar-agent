import json
import traceback

import azure.functions as func

from src.services.graph_services import (
    GraphService,
)

from src.services.meeting_mapper import (
    MeetingMapper,
)

from src.services.priority_services import (
    PriorityService,
)

from src.services.decision_services import (
    DecisionService,
)

from src.services.response_service import (
    ResponseService,
)

bp = func.Blueprint()


@bp.route(
    route="calendar/webhook",
    methods=["GET", "POST"],
    auth_level=func.AuthLevel.ANONYMOUS,
)
def calendar_webhook(
    req: func.HttpRequest,
) -> func.HttpResponse:

    # ==========================================================
    # Validation Token
    # ==========================================================

    validation_token = req.params.get(
        "validationToken"
    )

    if validation_token:

        print(
            "SUBSCRIPTION VALIDATION RECEIVED"
        )

        return func.HttpResponse(
            validation_token,
            status_code=200,
            mimetype="text/plain",
        )

    try:

        payload = req.get_json()

        print(
            "\n" + "=" * 80
        )

        print(
            "WEBHOOK VERSION 3"
        )

        print(
            "=" * 80
        )

        print(
            json.dumps(
                payload,
                indent=2,
            )
        )

        graph_service = (
            GraphService()
        )

        response_service = (
            ResponseService()
        )

        print(
            f"\nCEO EMAIL: "
            f"{graph_service.settings.ceo_email}"
        )

        print(
            f"AUTH MODE: "
            f"{graph_service.settings.auth_mode}"
        )

        # ======================================================
        # Process Notifications
        # ======================================================

        for item in payload.get(
            "value",
            [],
        ):

            resource_data = (
                item.get(
                    "resourceData",
                    {},
                )
            )

            event_id = (
                resource_data.get(
                    "id"
                )
            )

            change_type = (
                item.get(
                    "changeType"
                )
            )

            if not event_id:

                print(
                    "NO EVENT ID FOUND"
                )

                continue

            print(
                "\n" + "=" * 80
            )

            print(
                f"EVENT ID: "
                f"{event_id}"
            )

            print(
                f"CHANGE TYPE: "
                f"{change_type}"
            )

            print(
                "=" * 80
            )

            # ==============================================
            # Fetch Event
            # ==============================================

            print(
                "\nCALLING GRAPH"
            )

            event = (
                graph_service
                .get_event(
                    event_id
                )
            )

            print(
                "GRAPH CALL COMPLETED"
            )

            print(
                json.dumps(
                    event,
                    indent=2,
                    default=str,
                )
            )

            # ==============================================
            # Map Event
            # ==============================================

            meeting = (
                MeetingMapper
                .from_graph_event(
                    event
                )
            )

            print(
                "\nMAPPED MEETING"
            )

            print(
                json.dumps(
                    meeting.model_dump(),
                    indent=2,
                    default=str,
                )
            )

            # ==============================================
            # Priority
            # ==============================================

            priority = (
                PriorityService
                .calculate_priority(
                    meeting
                )
            )

            print(
                "\nPRIORITY RESULT"
            )

            print(
                priority.model_dump()
            )

            # ==============================================
            # Decision
            # ==============================================

            decision = (
                DecisionService
                .evaluate(
                    meeting=meeting,
                    priority_score=priority,
                    conflict_result=None,
                    invitation_id=(
                        meeting.event_id
                    ),
                )
            )

            print(
                "\nDECISION RESULT"
            )

            print(
                decision.model_dump()
            )

            # ==============================================
            # Execute Response
            # ==============================================

            executed = (
                response_service
                .execute(
                    decision
                )
            )

            print(
                f"\nRESPONSE EXECUTED: "
                f"{executed}"
            )

        return func.HttpResponse(
            "OK",
            status_code=200,
        )

    except Exception as ex:

        print(
            f"Webhook Error: "
            f"{str(ex)}"
        )

        print(
            traceback.format_exc()
        )

        return func.HttpResponse(
            "ERROR",
            status_code=500,
        )