# src/functions/graph_webhook/ later in production

import json

import azure.functions as func

from src.config.container import (
    ServiceContainer,
)

bp = func.Blueprint()

logger = ServiceContainer.get_logger(
    __name__
)


@bp.route(
    route="create-subscription",
    methods=["POST"],
)

## Not required in production
def create_subscription(
    req: func.HttpRequest,
) -> func.HttpResponse:

    try:

        service = (
            ServiceContainer
            .get_subscription_service()
        )

        result = (
            service.create_subscription()
        )

        return func.HttpResponse(
            body=json.dumps(
                result
            ),
            mimetype="application/json",
            status_code=200,
        )

    except Exception as ex:

        logger.exception(
            "Create subscription failed"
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


@bp.route(
    route="calendar-notification",
    methods=["POST"],
)
def calendar_notification(
    req: func.HttpRequest,
) -> func.HttpResponse:

    try:

        body = req.get_json()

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

    event_id = body.get(
        "event_id"
    )

    change_type = body.get(
        "change_type"
    )

    if not event_id:

        return func.HttpResponse(
            body=json.dumps(
                {
                    "success": False,
                    "error": (
                        "event_id is required"
                    ),
                }
            ),
            mimetype="application/json",
            status_code=400,
        )

    if not change_type:

        return func.HttpResponse(
            body=json.dumps(
                {
                    "success": False,
                    "error": (
                        "change_type is required"
                    ),
                }
            ),
            mimetype="application/json",
            status_code=400,
        )

    try:

        service = (
            ServiceContainer
            .get_calendar_notification_service()
        )

        result = (
            service.calendar_notification(
                event_id,
                change_type,
            )
        )

        return func.HttpResponse(
            body=json.dumps(
                result
            ),
            mimetype="application/json",
            status_code=200,
        )

    except Exception as ex:

        logger.exception(
            "Calendar notification failed"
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