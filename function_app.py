"""
Azure Functions Entry Point.

Registers all HTTP and Timer triggers
for the CEO Calendar Agent.
"""

import azure.functions as func

from src.functions.health.functions import bp as health_bp
from src.functions.daily_briefing.functions import bp as daily_briefing_bp
from src.functions.invite_processor.functions import bp as invite_processor_bp
from src.functions.generate_briefing.functions import bp as generate_briefing_bp
from src.functions.run_workflow.functions import bp as run_workflow_bp
from src.functions.calendar_webhook.functions import bp as calendar_webhook_bp
from src.functions.subscription_renewal.functions import bp as subscription_renewal_bp



from src.functions.scheduler.functions import bp as scheduler_bp
from src.functions.persona.functions import bp as persona_bp
from src.functions.learning.functions import bp as learning_bp
from src.functions.teams.functions import bp as teams_bp
from src.functions.graph_simulation.functions import bp as graph_simulation_bp
from src.functions.operations.functions import bp as operations_bp

app = func.FunctionApp(http_auth_level=func.AuthLevel.ANONYMOUS)

# Register blueprints
app.register_functions(health_bp)
app.register_functions(daily_briefing_bp)
app.register_functions(invite_processor_bp)
app.register_functions(generate_briefing_bp)
app.register_functions(run_workflow_bp)

app.register_functions(scheduler_bp)
app.register_functions(persona_bp)
app.register_functions(learning_bp)
app.register_functions(teams_bp)
app.register_functions(graph_simulation_bp)
app.register_functions(operations_bp)
app.register_functions(calendar_webhook_bp)
app.register_functions(subscription_renewal_bp)