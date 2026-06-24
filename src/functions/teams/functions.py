import json

import azure.functions as func

from src.config.container import ServiceContainer

bp = func.Blueprint()

logger = ServiceContainer.get_logger(__name__)


@bp.route(
    route="send-briefing",
    methods=["POST"],
)
def send_briefing(
    req: func.HttpRequest,
) -> func.HttpResponse:

    logger.info(
        "Send briefing request received."
    )

    try:

        service = (
            ServiceContainer
            .get_teams_service()
        )

        result = (
            service.send_briefing()
        )

        logger.info(
            "Briefing sent successfully."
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
            "Failed to send briefing."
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
    route="send-decision-card",
    methods=["POST"],
)
def send_decision_card(
    req: func.HttpRequest,
) -> func.HttpResponse:

    logger.info(
        "Send decision card request received."
    )

    try:

        service = (
            ServiceContainer
            .get_teams_service()
        )

        result = (
            service.send_decision_card()
        )

        logger.info(
            "Decision card sent successfully."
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
            "Failed to send decision card."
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