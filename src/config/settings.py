"""
Application configuration management.

This module loads all environment variables required by the
CEO Calendar Agent application and exposes them through a
cached Settings object.

The settings are loaded from:

1. Environment variables
2. .env file (during local development)

Usage:

    from src.config.settings import get_settings

    settings = get_settings()

    print(settings.client_id)
"""

from functools import lru_cache

from pydantic import Field

from pydantic_settings import (
    BaseSettings,
    SettingsConfigDict,
)


class Settings(BaseSettings):
    """
    Central application configuration.

    All application settings are loaded from environment
    variables and validated by Pydantic.
    """

    # ==========================================================
    # Microsoft Graph Configuration
    # ==========================================================

    auth_mode: str = Field(
        default="interactive",
        alias="AUTH_MODE",
    )

    auto_respond_enabled: bool = Field(
        default=False,
        alias="AUTO_RESPOND_ENABLED",
    )

    calendar_timezone: str = Field(
    default="Arabian Standard Time",
    alias="CALENDAR_TIMEZONE",
    )

    calendar_provider: str = Field(
        default="graph",
        alias="CALENDAR_PROVIDER",
    )
    
    teams_provider: str = Field(
        default="graph",
        alias="TEAMS_PROVIDER",
    )

    tenant_id: str = Field(
        default="",
        alias="TENANT_ID",
    )

    client_id: str = Field(
        alias="APP_CLIENT_ID",
    )

    client_secret: str = Field(
        default="",
        alias="APP_CLIENT_SECRET",
    )

    ceo_email: str = Field(
        alias="CEO_EMAIL",
    )

    graph_base_url: str = Field(
        default="https://graph.microsoft.com/v1.0",
        alias="GRAPH_BASE_URL",
    )

    graph_authority: str = Field(
        default="https://login.microsoftonline.com/common",
        alias="GRAPH_AUTHORITY",
    )

    graph_scopes: str = Field(
        default="User.Read,Calendars.Read,Calendars.ReadWrite",
        alias="GRAPH_SCOPES",
    )

    graph_timeout: int = Field(
    default=30,
    alias="GRAPH_TIMEOUT",
    )

    
    # ==========================================================
    # Azure OpenAI Configuration
    # ==========================================================

    openai_endpoint: str = Field(
        default="",
        alias="OPENAI_ENDPOINT",
    )

    openai_api_key: str = Field(
        default="",
        alias="OPENAI_API_KEY",
    )

    openai_deployment: str = Field(
        default="",
        alias="OPENAI_DEPLOYMENT",
    )

    # ==========================================================
    # Foundry Configuration
    # ==========================================================
    foundry_project_ep: str = Field(
        default="",
        alias="FOUNDRY_PROJECT_ENDPOINT",
    )

    # ==========================================================
    # Application Configuration
    # ==========================================================

    environment: str = Field(
        default="local",
        alias="ENVIRONMENT",
    )

    log_level: str = Field(
        default="INFO",
        alias="LOG_LEVEL",
    )

    # ==========================================================
    # Helper Properties
    # ==========================================================

    @property
    def scopes(self) -> list[str]:
        """
        Convert comma-separated scopes into a list.

        Example:

            User.Read,Calendars.Read

        becomes:

            [
                "User.Read",
                "Calendars.Read",
            ]
        """

        return [
            scope.strip()
            for scope in self.graph_scopes.split(",")
            if scope.strip()
        ]

    # ==========================================================
    # Pydantic Configuration
    # ==========================================================

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )


@lru_cache
def get_settings() -> Settings:
    """
    Return a cached Settings instance.

    The first call loads configuration from the environment
    and .env file.

    Subsequent calls return the cached Settings object,
    avoiding repeated parsing and validation.
    """

    return Settings()