"""
Microsoft Graph Service.

Handles authentication and communication
with Microsoft Graph API.
"""

import logging
from datetime import datetime
from datetime import timedelta
from datetime import timezone
from typing import Any

from datetime import datetime, timedelta, timezone

import msal

from requests import Session
from requests.adapters import HTTPAdapter

from urllib3.util.retry import Retry

from src.config.settings import (
    get_settings,
)


logger = logging.getLogger(__name__)


class GraphService:
    """
    Service for Microsoft Graph operations.
    """

    def __init__(self) -> None:
        """
        Initialize Graph Service.
        """

        self.settings = get_settings()

        self.authority = (
            "https://login.microsoftonline.com/"
            f"{self.settings.tenant_id}"
        )

        self.scope = [
            "https://graph.microsoft.com/.default"
        ]

        retry_strategy = Retry(
            total=5,
            connect=5,
            read=5,
            backoff_factor=2,
            status_forcelist=[
                429,
                500,
                502,
                503,
                504,
            ],
        )

        adapter = HTTPAdapter(
            max_retries=retry_strategy
        )

        self.session = Session()

        self.session.mount(
            "https://",
            adapter,
        )

        self._cached_token = None
        self._token_expiry = None

    # ==========================================================
    # Authentication
    # ==========================================================


    def get_access_token(
        self,
    ) -> str:
        """
        Generate Microsoft Graph access token.

        Supports:

        - Interactive authentication
        (local development / personal account)

        - Confidential client authentication
        (service principal / production)
        """

        # Return cached token if valid
        if (
            self._cached_token
            and self._token_expiry
            and datetime.now(timezone.utc)
            < self._token_expiry
        ):
            return self._cached_token

        if (
            self.settings.auth_mode.lower()
            == "interactive"
        ):
            return self._get_interactive_token()

        return self._get_confidential_token()


    def _get_interactive_token(
        self,
    ) -> str:
        """
        Interactive login for local development.

        Example:
            paneer.selvam@live.com
        """

        app = msal.PublicClientApplication(
            client_id=self.settings.client_id,
            authority=self.settings.graph_authority,
        )

        result = app.acquire_token_interactive(
            scopes=self.settings.scopes,
            prompt="select_account",
        )

        if "access_token" not in result:
            raise RuntimeError(
                f"Authentication Failed: {result}"
            )

        self._cached_token = result[
            "access_token"
        ]

        expires_in = result.get(
            "expires_in",
            3599,
        )

        self._token_expiry = (
            datetime.now(timezone.utc)
            + timedelta(
                seconds=expires_in - 300
            )
        )

        return self._cached_token


    def _get_confidential_token(
        self,
    ) -> str:
        """
        Service Principal authentication.

        Used for:
        - ECEAD
        - Azure Functions
        - Production deployments
        """

        app = (
            msal.ConfidentialClientApplication(
                client_id=self.settings.client_id,
                client_credential=self.settings.client_secret,
                authority=self.authority,
            )
        )

        result = (
            app.acquire_token_for_client(
                scopes=self.scope
            )
        )

        if "access_token" not in result:
            raise RuntimeError(
                f"Authentication Failed: {result}"
            )

        self._cached_token = result[
            "access_token"
        ]

        expires_in = result.get(
            "expires_in",
            3599,
        )

        self._token_expiry = (
            datetime.now(timezone.utc)
            + timedelta(
                seconds=expires_in - 300
            )
        )

        return self._cached_token
    

    # ==========================================================
    # URL Helpers
    # ==========================================================

    def _get_user_path(
        self,
    ) -> str:
        """
        Returns the appropriate Graph user path
        based on authentication mode.

        Interactive:
            /me

        Confidential:
            /users/{email}
        """

        if (
            self.settings.auth_mode.lower()
            == "interactive"
        ):
            return "me"

        return (
            f"users/"
            f"{self.settings.ceo_email}"
        )


    # ==========================================================
    # Internal Request Handler
    # ==========================================================

    def _make_request(
        self,
        method: str,
        endpoint: str,
        params: dict | None = None,
        payload: dict | None = None,
    ) -> dict[str, Any]:
        """
        Centralized Graph request handler.
        """

        access_token = (
            self.get_access_token()
        )

        headers = {
            "Authorization":
                f"Bearer {access_token}",

            "Content-Type":
                "application/json",

            "Prefer":
                (
                    f'outlook.timezone="'
                    f'{self.settings.calendar_timezone}'
                    f'"'
                ),
        }

        response = (
            self.session.request(
                method=method,
                url=endpoint,
                headers=headers,
                params=params,
                json=payload,
                timeout=self.settings.graph_timeout,
            )
        )

        logger.info(
            "%s %s -> %s",
            method,
            endpoint,
            response.status_code,
        )

        response.raise_for_status()

        if not response.text:
            return {}

        return response.json()

    def _make_paginated_request(
        self,
        method: str,
        endpoint: str,
        params: dict | None = None,
    ) -> list[dict[str, Any]]:
        """
        Fetch all pages for a paginated endpoint.
        """
        results = []
        url = endpoint
        current_params = params

        while url:
            data = self._make_request(method, url, params=current_params)
            value = data.get("value", [])
            results.extend(value)

            next_link = data.get("@odata.nextLink")
            if next_link:
                url = next_link
                current_params = None  # NextLink already contains all parameters
            else:
                url = None

        return results

    # ==========================================================
    # User Operations
    # ==========================================================

    def get_user(
        self,
    ) -> dict[str, Any]:
        """
        Get CEO user profile.
        """

        url = (
            f"{self.settings.graph_base_url}"
            f"/{self._get_user_path()}"
        )

        return self._make_request(
            "GET",
            url,
        )

    def list_users(
        self,
    ) -> list[dict[str, Any]]:
        """
        List Entra users.
        """

        url = (
            f"{self.settings.graph_base_url}"
            "/users"
        )

        return self._make_paginated_request(
            "GET",
            url,
            params={
                "$top": 20,
            },
        )

    # ==========================================================
    # Calendar Operations
    # ==========================================================

    def get_today_events(
        self,
    ) -> list[dict]:
        """
        Get today's calendar events.
        """

        now = datetime.now(timezone.utc)

        start_time = (
            now.replace(
                hour=0,
                minute=0,
                second=0,
                microsecond=0,
            )
            .isoformat()
            .replace("+00:00", "Z")
        )

        end_time = (
            (now + timedelta(days=1))
            .replace(
                hour=0,
                minute=0,
                second=0,
                microsecond=0,
            )
            .isoformat()
            .replace("+00:00", "Z")
        )

        url = (
            f"{self.settings.graph_base_url}"
            f"/{self._get_user_path()}"
            f"/calendarView"
        )

        return self._make_paginated_request(
            "GET",
            url,
            params={
                "startDateTime":
                    start_time,
                "endDateTime":
                    end_time,
            },
        )

    def get_event(
        self,
        event_id: str,
    ) -> dict[str, Any]:
        """
        Get a single event.
        """

        url = (
            f"{self.settings.graph_base_url}"
            f"/{self._get_user_path()}"
            f"/events/{event_id}"
        )

        return self._make_request(
            "GET",
            url,
        )

    def delete_event(
        self,
        event_id: str,
    ) -> bool:
        """
        Delete calendar event.
        """

        url = (
            f"{self.settings.graph_base_url}"
            f"/users/"
            f"{self.settings.ceo_email}"
            f"/events/{event_id}"
        )

        self._make_request(
            "DELETE",
            url,
        )

        return True

    # ==========================================================
    # Meeting Responses
    # ==========================================================

    def accept_meeting(
        self,
        event_id: str,
        comment: str = "",
    ) -> bool:
        """
        Accept meeting invitation.
        """

        url = (
            f"{self.settings.graph_base_url}"
            f"/{self._get_user_path()}"
            f"/events/{event_id}"
            f"/accept"
        )

        self._make_request(
            "POST",
            url,
            payload={
                "comment": comment,
                "sendResponse": True,
            },
        )

        return True


    def decline_meeting(
        self,
        event_id: str,
        comment: str = "",
    ) -> bool:
        """
        Decline meeting invitation.
        """

        url = (
            f"{self.settings.graph_base_url}"
            f"/{self._get_user_path()}"
            f"/events/{event_id}"
            f"/decline"
        )

        self._make_request(
            "POST",
            url,
            payload={
                "comment": comment,
                "sendResponse": True,
            },
        )

        return True

    def tentative_meeting(
        self,
        event_id: str,
        comment: str = "",
    ) -> bool:
        """
        Tentatively accept meeting.
        """

        url = (
            f"{self.settings.graph_base_url}"
            f"/{self._get_user_path()}"
            f"/events/{event_id}"
            f"/tentativelyAccept"
        )

        self._make_request(
            "POST",
            url,
            payload={
                "comment": comment,
                "sendResponse": True,
            },
        )

        return True

    # ==========================================================
    # Future Operations
    # ==========================================================

    def create_event(
        self,
        payload: dict,
    ) -> dict[str, Any]:
        """
        Create calendar event.
        """

        url = (
            f"{self.settings.graph_base_url}"
            f"/users/"
            f"{self.settings.ceo_email}"
            f"/events"
        )

        return self._make_request(
            "POST",
            url,
            payload=payload,
        )

    def update_event(
        self,
        event_id: str,
        payload: dict,
    ) -> dict[str, Any]:
        """
        Update calendar event.
        """

        url = (
            f"{self.settings.graph_base_url}"
            f"/users/"
            f"{self.settings.ceo_email}"
            f"/events/{event_id}"
        )

        return self._make_request(
            "PATCH",
            url,
            payload=payload,
        )

    # ==========================================================
    # Monitoring
    # ==========================================================

    def health_check(
        self,
    ) -> bool:
        """
        Validate Graph connectivity.
        """

        try:

            self.get_user()

            return True

        except Exception:

            logger.exception(
                "Graph health check failed"
            )

            return False
        
        
    def create_calendar_subscription(
        self,
        notification_url: str,
    ):
        url = (
            f"{self.settings.graph_base_url}"
            "/subscriptions"
        )

        expiration = (
            datetime.now(timezone.utc)
            + timedelta(hours=24)
        ).isoformat().replace("+00:00", "Z")

        payload = {
            "changeType": "created,updated",
            "notificationUrl": notification_url,
            "resource": (
                f"/{self._get_user_path}/events"
            ),
            "expirationDateTime": expiration,
            "clientState": "CEOCalendarAgent",
        }

        return self._make_request(
            "POST",
            url,
            payload=payload,
        )
    
    def debug_token(self):

        token = self.get_access_token()

        print(
            f"TOKEN PREFIX: "
            f"{token[:50]}"
        )

        return token
        
if __name__ == "__main__":  # pragma: no cover

    graph = GraphService()

    token = graph.get_access_token()

    logger.info(
        f"Token generated: "
        f"{token[:50]}..."
    )      