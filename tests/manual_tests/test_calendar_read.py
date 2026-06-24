from src.services.graph_services import (
    GraphService,
)

graph = GraphService()

events = graph.get_today_events()

for event in events:

    print(
        event["subject"]
    )