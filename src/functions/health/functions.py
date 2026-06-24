import json
from datetime import datetime

import azure.functions as func

from src.config.container import (
    ServiceContainer,
)

bp = func.Blueprint()

logger = ServiceContainer.get_logger(
    __name__
)


@bp.route(
    route="health",
    methods=["GET"],
)
def health(
    req: func.HttpRequest,
) -> func.HttpResponse:
    """
    Basic Health Check Endpoint.
    """

    logger.info(
        "Health endpoint invoked."
    )

    response = {
        "status": "healthy",
        "service": "ceo-calendar-agent",
        "version": "1.0.0",
        "timestamp": (
            datetime.utcnow()
            .isoformat()
        ),
    }

    return func.HttpResponse(
        body=json.dumps(
            response
        ),
        mimetype="application/json",
        status_code=200,
    )