"""
Test application settings.

Purpose:
    Verify that environment variables are loaded
    correctly through the Settings class.
"""

from src.config.settings import get_settings


def test_settings_load_successfully() -> None:
    """
    Verify settings are loaded from .env.
    """

    settings = get_settings()

    print("\n" + "=" * 60)
    print("SETTINGS TEST")
    print("=" * 60)

    print(f"Tenant ID      : {settings.tenant_id}")
    print(f"Client ID      : {settings.client_id}")
    print(f"Client Secret  : {settings.client_secret}")
    print(f"Graph Authority: {settings.graph_authority}")
    print(f"Graph Scopes   : {settings.graph_scopes}")
    print(f"CEO Email      : {settings.ceo_email}")
    print(f"Environment    : {settings.environment}")
    print(f"Log Level      : {settings.log_level}")

    print("\n✅ Settings loaded successfully")

    assert settings.tenant_id
    assert settings.client_id
    assert settings.client_secret
    assert settings.graph_scopes
    assert settings.graph_authority
    assert settings.ceo_email