# foundry/list_agents.py

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

project = AIProjectClient(
    endpoint="https://ceo-agents-tch.services.ai.azure.com/api/projects/ceo-agents",
    credential=DefaultAzureCredential(),
)

agents = project.agents.list()

for agent in agents:
    print("=" * 80)
    print(agent)