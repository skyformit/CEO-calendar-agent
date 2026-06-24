"""
Briefing Service Tests.
"""

import json
from datetime import date
from datetime import datetime
from pathlib import Path

from src.models.conflict_result import (
    ConflictResult,
)
from src.models.meetings import (
    Meeting,
)
from src.models.response import (
    Response,
)
from src.services.briefing_services import (
    BriefingService,
)


def build_meeting(
    index: int,
) -> Meeting:

    return Meeting(
        event_id=f"EVT{index}",
        subject=f"Meeting {index}",
        organizer="ceo@company.com",
        start_time=datetime(
            2026,
            6,
            15,
            10,
            0,
        ),
        end_time=datetime(
            2026,
            6,
            15,
            11,
            0,
        ),
        meeting_type="BOARD",
        external_attendees=[],
    )


def build_response(
    action: str,
    index: int,
) -> Response:

    return Response(
        response_id=f"RESP{index}",
        invitation_id=f"INV{index}",
        meeting_id=f"EVT{index}",
        action=action,
        decision_reason="Test",
    )


def build_conflict(
    index: int,
) -> ConflictResult:

    return ConflictResult(
        has_conflict=True,
        primary_meeting_id=f"EVT{index}",
        conflicting_meeting_id=f"EVT{index+1}",
        overlap_minutes=30,
        conflict_reason="Overlap",
    )


def test_briefing_service():

    json_file = (
        Path(__file__).parent
        / "mock_briefing_service.json"
    )

    with open(
        json_file,
        encoding="utf-8",
    ) as file:

        scenarios = json.load(file)

    for scenario in scenarios:

        meetings = []

        for i in range(
            scenario["meeting_count"]
        ):
            meetings.append(
                build_meeting(i)
            )

        responses = []

        for i in range(
            scenario["accepted"]
        ):
            responses.append(
                build_response(
                    "Accept",
                    i,
                )
            )

        for i in range(
            scenario["tentative"]
        ):
            responses.append(
                build_response(
                    "Tentative",
                    i + 100,
                )
            )

        for i in range(
            scenario["declined"]
        ):
            responses.append(
                build_response(
                    "Decline",
                    i + 200,
                )
            )

        for i in range(
            scenario["review"]
        ):
            responses.append(
                build_response(
                    "Review",
                    i + 300,
                )
            )

        conflicts = []

        for i in range(
            scenario["conflicts"]
        ):
            conflicts.append(
                build_conflict(i)
            )

        briefing = (
            BriefingService
            .generate_briefing(
                meetings=meetings,
                responses=responses,
                conflicts=conflicts,
                briefing_date=date(
                    2026,
                    6,
                    15,
                ),
            )
        )

        assert (
            briefing.total_meetings
            == scenario[
                "meeting_count"
            ]
        )

        assert (
            briefing.conflict_count
            == scenario[
                "conflicts"
            ]
        )

        assert (
            briefing.summary
            is not None
        )

        assert (
            briefing.recommendations
            is not None
        )
