"""
Subscription Renewal Function.

Runs on schedule and renews all
active Microsoft Graph subscriptions.

Used by:
    - Azure Timer Trigger
    - CEO Calendar Agent
"""

import logging

import azure.functions as func

from src.providers.graph.graph_provider import (
    GraphProvider,
)

from src.services.subscription_service import (
    SubscriptionService,
)

bp = func.Blueprint()


@bp.timer_trigger(
    schedule="0 0 7 * * *",
    arg_name="timer",
    run_on_startup=False,
    use_monitor=True,
)
def subscription_renewal(
    timer: func.TimerRequest,
) -> None:
    """
    Renew Graph webhook subscriptions.

    Executes every 12 hours.
    """

    logging.info(
        "=" * 80
    )

    logging.info(
        "SUBSCRIPTION RENEWAL STARTED"
    )

    logging.info(
        "=" * 80
    )

    try:

        provider = (
            GraphProvider()
        )

        service = (
            SubscriptionService(
                provider
            )
        )

        subscriptions = (
            service.list_subscriptions()
        )

        logging.info(
            f"Found "
            f"{len(subscriptions)} "
            f"subscription(s)"
        )

        results = (
            service.renew_all_subscriptions()
        )

        logging.info(
            f"Renewed "
            f"{len(results)} "
            f"subscription(s)"
        )

        for result in results:

            logging.info(
                f"Subscription: "
                f"{result.get('id')}"
            )

            logging.info(
                f"Expiration: "
                f"{result.get('expirationDateTime')}"
            )

        logging.info(
            "SUBSCRIPTION RENEWAL COMPLETED"
        )

    except Exception as ex:

        logging.exception(
            f"Subscription renewal failed: "
            f"{str(ex)}"
        )