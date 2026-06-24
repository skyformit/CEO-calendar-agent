"""
Briefing Service Validation Tests.
"""

from datetime import date

from src.services.briefing_services import (
    BriefingService,
)


def test_empty_briefing():

    briefing = (
        BriefingService
        .generate_briefing(
            meetings=[],
            responses=[],
            conflicts=[],
            briefing_date=date(
                2026,
                6,
                15,
            ),
        )
    )

    assert (
        briefing.total_meetings
        == 0
    )


def test_summary_exists():

    briefing = (
        BriefingService
        .generate_briefing(
            meetings=[],
            responses=[],
            conflicts=[],
        )
    )

    assert (
        briefing.summary
        is not None
    )


def test_recommendations_exist():

    briefing = (
        BriefingService
        .generate_briefing(
            meetings=[],
            responses=[],
            conflicts=[],
        )
    )

    assert (
        briefing.recommendations
        is not None
    )


def test_conflict_count_zero():

    briefing = (
        BriefingService
        .generate_briefing(
            meetings=[],
            responses=[],
            conflicts=[],
        )
    )

    assert (
        briefing.conflict_count
        == 0
    )


def test_default_recommendation():

    briefing = (
        BriefingService
        .generate_briefing(
            meetings=[],
            responses=[],
            conflicts=[],
        )
    )

    assert (
        "No action required."
        in briefing.recommendations
    )


def test_briefing_date_exists():

    briefing = (
        BriefingService
        .generate_briefing(
            meetings=[],
            responses=[],
            conflicts=[],
        )
    )

    assert (
        briefing.briefing_date
        is not None
    )

