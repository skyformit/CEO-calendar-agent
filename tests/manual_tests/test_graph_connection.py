# tests/manual_test/test_graph_connection.py

from src.services.graph_services import (
    GraphService,
)

graph = GraphService()

user = graph.get_user()

print(user)