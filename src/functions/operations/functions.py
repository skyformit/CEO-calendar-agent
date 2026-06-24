import azure.functions as func
import json

bp = func.Blueprint()

@bp.route(route="health-detailed", methods=["GET"])
def health_detailed(req: func.HttpRequest) -> func.HttpResponse:
    result = {
        "status": "healthy",
        "providers": "healthy",
        "services": "healthy"
    }
    return func.HttpResponse(body=json.dumps(result), mimetype="application/json", status_code=200)

@bp.route(route="config-validation", methods=["GET"])
def config_validation(req: func.HttpRequest) -> func.HttpResponse:
    result = {
        "valid": True
    }
    return func.HttpResponse(body=json.dumps(result), mimetype="application/json", status_code=200)
