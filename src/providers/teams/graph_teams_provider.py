# Implemented after graph availability

from src.providers.teams.teams_provider import (
    TeamsProvider,
)

from src.services.graph_services import (
    GraphService,
)


class GraphTeamsProvider(
    TeamsProvider,
):
    """
    Microsoft Teams Provider.

    Sends:
    - Executive Briefings
    - Decision Cards
    - Teams Messages

    using Microsoft Graph.
    """

    def __init__(
        self,
        graph_service: GraphService,
    ) -> None:

        self.graph_service = (
            graph_service
        )

    def send_briefing(
        self,
        briefing: dict | None = None,
    ) -> dict:
        """
        Send briefing to Teams.

        Parameters
        ----------
        briefing : dict
            Briefing payload.
        """

        if briefing is None:

            briefing = {
                "title":
                    "CEO Daily Briefing",
                "message":
                    "No briefing content provided.",
            }

        # ==================================================
        # Future Graph Call
        # ==================================================

        # self.graph_service.send_teams_message(
        #     channel_id=...,
        #     message=...
        # )

        return {
            "success": True,
            "provider": "graph",
            "message_type": "briefing",
            "payload": briefing,
        }

    def send_decision_card(
        self,
        card_data: dict | None = None,
    ) -> dict:
        """
        Send Adaptive Card.

        Parameters
        ----------
        card_data : dict
            Adaptive card payload.
        """

        if card_data is None:

            card_data = {
                "card_type":
                    "decision",
                "message":
                    "No card payload provided.",
            }

        # ==================================================
        # Future Graph Call
        # ==================================================

        # self.graph_service.send_adaptive_card(
        #     chat_id=...,
        #     card=...
        # )

        return {
            "success": True,
            "provider": "graph",
            "message_type": "decision_card",
            "payload": card_data,
        }