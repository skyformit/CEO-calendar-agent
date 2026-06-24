"""
Subscription Service.

Handles Microsoft Graph webhook
subscription lifecycle management.

Used by:
    - Azure Timer Trigger
    - Webhook Setup Scripts
    - CEO Calendar Agent
"""

from src.providers.graph.graph_provider import (
    GraphProvider,
)


class SubscriptionService:

    def __init__(
        self,
        provider: GraphProvider,
    ):
        self.provider = provider

    def create_subscription(
        self,
    ) -> dict:
        """
        Create new Graph subscription.
        """

        return (
            self.provider
            .create_subscription()
        )

    def renew_subscription(
        self,
        subscription_id: str,
    ) -> dict:
        """
        Renew existing subscription.
        """

        return (
            self.provider
            .renew_subscription(
                subscription_id
            )
        )

    def get_subscription(
        self,
        subscription_id: str,
    ) -> dict:
        """
        Get subscription details.
        """

        return (
            self.provider
            .get_subscription(
                subscription_id
            )
        )

    def list_subscriptions(
        self,
    ) -> list[dict]:
        """
        List active subscriptions.
        """

        return (
            self.provider
            .list_subscriptions()
        )

    def delete_subscription(
        self,
        subscription_id: str,
    ) -> bool:
        """
        Delete subscription.
        """

        return (
            self.provider
            .delete_subscription(
                subscription_id
            )
        )

    def renew_all_subscriptions(
        self,
    ) -> list[dict]:
        """
        Renew all active subscriptions.
        """

        results = []

        subscriptions = (
            self.list_subscriptions()
        )

        for subscription in subscriptions:

            subscription_id = (
                subscription.get("id")
            )

            if not subscription_id:
                continue

            result = (
                self.renew_subscription(
                    subscription_id
                )
            )

            results.append(result)

        return results