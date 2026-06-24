import azure.functions as func
import json
from src.config.container import ServiceContainer

bp = func.Blueprint()
logger = ServiceContainer.get_logger(__name__)

@bp.route(route="persona-status", methods=["GET"])
def persona_status(req: func.HttpRequest) -> func.HttpResponse:
    service = ServiceContainer.get_persona_service()
    result = service.get_status()
    return func.HttpResponse(body=json.dumps(result), mimetype="application/json", status_code=200)

@bp.route(
    route="persona-feedback",
    methods=["POST"],
)
def persona_feedback(
    req: func.HttpRequest,
) -> func.HttpResponse:

    logger.info(
        "Persona feedback received."
    )

    try:

        req_body = (
            req.get_json()
        )

    except ValueError:

        return func.HttpResponse(
            body=json.dumps(
                {
                    "success": False,
                    "error":
                        "Invalid JSON",
                }
            ),
            mimetype=
                "application/json",
            status_code=400,
        )

    required = [
        "meeting_id",
        "recommended_action",
        "actual_action",
    ]

    for field in required:

        if field not in req_body:

            return func.HttpResponse(
                body=json.dumps(
                    {
                        "success": False,
                        "error":
                            f"Missing field: {field}",
                    }
                ),
                mimetype=
                    "application/json",
                status_code=400,
            )

    service = (
        ServiceContainer
        .get_persona_service()
    )

    result = (
        service.record_feedback(
            req_body[
                "meeting_id"
            ],
            req_body[
                "recommended_action"
            ],
            req_body[
                "actual_action"
            ],
        )
    )

    return func.HttpResponse(
        body=json.dumps(
            result,
            indent=2,
        ),
        mimetype=
            "application/json",
        status_code=200,
    )

@bp.route(route="persona-score", methods=["POST"])
def persona_score(req: func.HttpRequest) -> func.HttpResponse:
    service = ServiceContainer.get_persona_service()
    result = service.get_score()
    return func.HttpResponse(body=json.dumps(result), mimetype="application/json", status_code=200)
