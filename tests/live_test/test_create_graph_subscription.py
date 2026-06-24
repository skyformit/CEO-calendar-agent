from src.services.graph_services import (
    GraphService,
)


def test_create_graph_subscription():

    print("\n" + "=" * 80)
    print("CREATE GRAPH SUBSCRIPTION TEST")
    print("=" * 80)

    graph_service = (
        GraphService()
    )

    webhook_url = (
        "https://"
        "ceo-calendar-agent-dev-gaadbuajgbhudgge."
        "centralindia-01.azurewebsites.net"
        "/api/calendar/webhook"
    )

    result = (
        graph_service
        .create_calendar_subscription(
            webhook_url
        )
    )

    print("\nSubscription Created")
    print("-" * 80)

    print(
        f"ID: "
        f"{result.get('id')}"
    )

    print(
        f"Resource: "
        f"{result.get('resource')}"
    )

    print(
        f"Change Type: "
        f"{result.get('changeType')}"
    )

    print(
        f"Notification URL: "
        f"{result.get('notificationUrl')}"
    )

    assert result is not None
    assert "id" in result