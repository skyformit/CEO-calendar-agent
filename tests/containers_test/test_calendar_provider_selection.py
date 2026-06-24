from src.config.container import ServiceContainer


def test_calendar_provider_selection():

    provider = ServiceContainer.get_calendar_provider()

    print(
        "\nProvider Type:",
        type(provider).__name__
    )

    assert provider is not None