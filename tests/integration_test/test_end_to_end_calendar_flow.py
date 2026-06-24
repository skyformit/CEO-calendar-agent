"""
CEO Calendar Agent
End-to-End Integration Test

Workflow:

Meeting
   ↓
Conflict Analysis
   ↓
Priority Engine
   ↓
Decision Engine
   ↓
Briefing Generation
"""

import json
import time

from datetime import datetime
from pathlib import Path

from src.models.meetings import Meeting
from src.models.conflict_result import (
    ConflictResult,
)

from src.services.priority_services import (
    PriorityService,
)

from src.services.decision_services import (
    DecisionService,
)

from src.services.briefing_services import (
    BriefingService,
)


# ==========================================================
# Helpers
# ==========================================================

def banner(
    title: str,
) -> None:

    print("\n")
    print("=" * 80)
    print(title)
    print("=" * 80)


def build_meeting(
    meeting_type: str,
    requires_ceo: bool,
    is_protected: bool,
    has_conflict: bool,
) -> Meeting:

    return Meeting(
        event_id="EVT001",
        subject="Board Review",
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
        meeting_type=meeting_type,
        requires_ceo=requires_ceo,
        is_protected=is_protected,
        has_conflict=has_conflict,
        external_attendees=[],
    )


def build_conflict(
    has_conflict: bool,
) -> ConflictResult:

    return ConflictResult(
        has_conflict=has_conflict,
        primary_meeting_id="EVT001",
        conflicting_meeting_id=(
            "EVT002"
            if has_conflict
            else None
        ),
        overlap_minutes=(
            30
            if has_conflict
            else 0
        ),
        conflict_reason=(
            "Schedule overlap"
            if has_conflict
            else "No conflict detected"
        ),
    )


# ==========================================================
# Integration Test
# ==========================================================

def test_end_to_end_calendar_flow():

    json_file = (
        Path(__file__).parent
        / "mock_end_to_end_flow.json"
    )

    with open(
        json_file,
        encoding="utf-8",
    ) as file:

        scenarios = json.load(file)

    banner(
        "CEO CALENDAR AGENT - END TO END FLOW"
    )

    for scenario in scenarios:

        banner(
            f"TEST CASE: "
            f"{scenario['test_case']}"
        )

        # ==================================================
        # STEP 1
        # ==================================================

        meeting = build_meeting(
            meeting_type=scenario[
                "meeting_type"
            ],
            requires_ceo=scenario[
                "requires_ceo"
            ],
            is_protected=scenario[
                "is_protected"
            ],
            has_conflict=scenario[
                "has_conflict"
            ],
        )

        banner(
            "STEP 1: CREATE MEETING"
        )

        print(
            f"Subject        : "
            f"{meeting.subject}"
        )

        print(
            f"Meeting Type   : "
            f"{meeting.meeting_type}"
        )

        print(
            f"CEO Required   : "
            f"{meeting.requires_ceo}"
        )

        print(
            f"Protected      : "
            f"{meeting.is_protected}"
        )

        print(
            f"Conflict Flag  : "
            f"{meeting.has_conflict}"
        )

        print(
            "\n✓ Meeting Created"
        )

        time.sleep(1)

        # ==================================================
        # STEP 2
        # ==================================================

        conflict = build_conflict(
            scenario[
                "has_conflict"
            ]
        )

        banner(
            "STEP 2: CONFLICT ANALYSIS"
        )

        print(
            f"Conflict Found : "
            f"{conflict.has_conflict}"
        )

        print(
            f"Reason         : "
            f"{conflict.conflict_reason}"
        )

        print(
            "\n✓ Conflict Analysis Complete"
        )

        time.sleep(1)

        # ==================================================
        # STEP 3
        # ==================================================

        priority = (
            PriorityService
            .calculate_priority(
                meeting
            )
        )

        banner(
            "STEP 3: PRIORITY ENGINE"
        )

        print(
            f"Priority Score : "
            f"{priority.score}"
        )

        print(
            f"Priority Level : "
            f"{priority.priority_level}"
        )

        print(
            "\nScoring Factors"
        )

        for factor in (
            priority.scoring_factors
        ):

            print(
                f" • "
                f"{factor.factor_name}"
                f" = "
                f"{factor.score}"
            )

        print(
            "\n✓ Priority Calculated"
        )

        time.sleep(1)

        # ==================================================
        # STEP 4
        # ==================================================

        decision = (
            DecisionService
            .evaluate(
                meeting=meeting,
                priority_score=priority,
                conflict_result=conflict,
                invitation_id="INV001",
            )
        )

        banner(
            "STEP 4: DECISION ENGINE"
        )

        print(
            f"Action         : "
            f"{decision.action}"
        )

        print(
            f"Confidence     : "
            f"{decision.confidence_score}"
        )

        print(
            f"Reason         : "
            f"{decision.decision_reason}"
        )

        print(
            "\n✓ Decision Generated"
        )

        time.sleep(1)

        # ==================================================
        # STEP 5
        # ==================================================

        briefing = (
            BriefingService
            .generate_briefing(
                meetings=[
                    meeting
                ],
                responses=[
                    decision
                ],
                conflicts=[
                    conflict
                ],
            )
        )

        banner(
            "STEP 5: BRIEFING GENERATION"
        )

        banner(
        "STEP 5: BRIEFING GENERATION"
        )

        print(
            f"Briefing Date  : "
            f"{briefing.briefing_date}"
        )

        print(
            f"Total Meetings : "
            f"{len(briefing.meetings)}"
        )

        print(
            "\nExecutive Summary"
        )

        print(
            "-" * 50
        )

        print(
            briefing.summary
        )

        print(
            "\nRecommendations"
        )

        for recommendation in (
            briefing.recommendations
        ):

            print(
                f" • {recommendation}"
            )

        print(
            "\n✓ Briefing Generated"
        )

        time.sleep(1)