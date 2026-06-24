from src.services.graph_services import (
    GraphService,
)

from src.services.meeting_mapper import (
    MeetingMapper,
)

graph = GraphService()

events = graph.get_today_events()

for event in events:

    meeting = (
        MeetingMapper
        .from_graph_event(event)
    )

    print(
        meeting.model_dump()
    )