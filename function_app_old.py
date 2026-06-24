"""
Azure Functions Entry Point.

Registers all HTTP triggers
for the CEO Calendar Agent.
"""

import azure.functions as func


app = func.FunctionApp(
    http_auth_level=func.AuthLevel.ANONYMOUS
)

#later: func.AuthLevel.FUNCTION or func.AuthLevel.ADMIN

from src.functions.health.functions import health
from src.functions.run_workflow.functions import run_workflow