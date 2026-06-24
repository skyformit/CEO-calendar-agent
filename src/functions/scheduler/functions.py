import json

import azure.functions as func

from src.config.container import (
    ServiceContainer,
)

bp = func.Blueprint()

logger = ServiceContainer.get_logger(
    __name__
)


def get_event_id(
    req: func.HttpRequest,
) -> str | None:
    """
    Extract event_id from request.

    Supports:
    1. Query Parameter
    2. JSON Body
    """

    event_id = req.params.get(
        "event_id"
    )

    if event_id:
        return event_id

    try:

        body = req.get_json()

        event_id = body.get(
            "event_id"
        )

        if event_id:
            return event_id

    except Exception:
        pass

    return None


def validate_event_id(
    event_id: str | None,
) -> func.HttpResponse | None:
    """
    Validate event_id exists.
    """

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

    return None


@bp.route(
    route="accept-invite",
    methods=["POST"],
)
def accept_invite(
    req: func.HttpRequest,
) -> func.HttpResponse:

    try:

        event_id = get_event_id(
            req
        )

        validation_error = (
            validate_event_id(
                event_id
            )
        )

        if validation_error:
            return validation_error

        service = (
            ServiceContainer
            .get_scheduler_service()
        )

        result = (
            service.accept_invite(
                event_id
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
            "Accept invite failed"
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
    route="decline-invite",
    methods=["POST"],
)
def decline_invite(
    req: func.HttpRequest,
) -> func.HttpResponse:

    try:

        event_id = get_event_id(
            req
        )

        validation_error = (
            validate_event_id(
                event_id
            )
        )

        if validation_error:
            return validation_error

        service = (
            ServiceContainer
            .get_scheduler_service()
        )

        result = (
            service.decline_invite(
                event_id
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
            "Decline invite failed"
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
    route="tentative-invite",
    methods=["POST"],
)
def tentative_invite(
    req: func.HttpRequest,
) -> func.HttpResponse:

    try:

        event_id = get_event_id(
            req
        )

        validation_error = (
            validate_event_id(
                event_id
            )
        )

        if validation_error:
            return validation_error

        service = (
            ServiceContainer
            .get_scheduler_service()
        )

        result = (
            service.tentative_invite(
                event_id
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
            "Tentative invite failed"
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
    route="cancel-event",
    methods=["POST"],
)
def cancel_event(
    req: func.HttpRequest,
) -> func.HttpResponse:

    try:

        event_id = get_event_id(
            req
        )

        validation_error = (
            validate_event_id(
                event_id
            )
        )

        if validation_error:
            return validation_error

        service = (
            ServiceContainer
            .get_scheduler_service()
        )

        result = (
            service.cancel_event(
                event_id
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
            "Cancel event failed"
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
    route="scheduler-status",
    methods=["GET"],
)
def scheduler_status(
    req: func.HttpRequest,
) -> func.HttpResponse:

    try:

        service = (
            ServiceContainer
            .get_scheduler_service()
        )

        result = (
            service
            .get_scheduler_report()
        )

        return func.HttpResponse(
            body=json.dumps(
                result,
                indent=2,
            ),
            mimetype="application/json",
            status_code=200,
        )

    except Exception as ex:

        logger.exception(
            "Scheduler status failed"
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