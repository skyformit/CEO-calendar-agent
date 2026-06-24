import json

import azure.functions as func

bp = func.Blueprint()

from src.providers.mock_calendar_provider import (
    MockCalendarProvider,
)

from src.workflows.ceo_calendar_workflow import (
    CEOCalendarWorkflow,
)


@bp.route(
    route="run-workflow",
    methods=["POST"],
)
def run_workflow(
    req: func.HttpRequest,
    ) -> func.HttpResponse:
    """
    Execute CEO Calendar Workflow.
    """

    try:

        provider = (
            MockCalendarProvider()
        )

        workflow = (
            CEOCalendarWorkflow(
                provider=provider
            )
        )

        result = workflow.run()

        response = {
            "success": True,
            "meetings": len(
                result.meetings
            ),
            "conflicts": len(
                result.conflicts
            ),
            "priorities": len(
                result.priorities
            ),
            "responses": len(
                result.responses
            ),
            "summary": (
                result.briefing.summary
            ),
            "recommendations": (
                result.briefing.recommendations
            ),
        }

        return func.HttpResponse(
            body=json.dumps(
                response,
                indent=2,
            ),
            mimetype="application/json",
            status_code=200,
        )

    except Exception as ex:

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