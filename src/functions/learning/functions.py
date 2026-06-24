import json

import azure.functions as func

from src.config.container import ServiceContainer

bp = func.Blueprint()

logger = ServiceContainer.get_logger(__name__)


@bp.route(
    route="train-persona",
    methods=["POST"],
)
def train_persona(
    req: func.HttpRequest,
) -> func.HttpResponse:

    logger.info(
        "Train persona request received."
    )

    try:

        service = (
            ServiceContainer
            .get_learning_service()
        )

        result = (
            service.train_persona()
        )

        logger.info(
            "Persona training completed."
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
            "Persona training failed."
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
    route="learning-report",
    methods=["GET"],
)
def learning_report(
    req: func.HttpRequest,
) -> func.HttpResponse:

    logger.info(
        "Learning report request received."
    )

    try:

        service = (
            ServiceContainer
            .get_learning_service()
        )

        result = (
            service.get_learning_report()
        )

        logger.info(
            "Learning report generated."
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
            "Learning report generation failed."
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