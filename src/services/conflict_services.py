"""
Conflict Detection Service.

Detects scheduling conflicts between
meetings and determines whether
calendar overlaps exist.

Used by:
    - DecisionService
    - PriorityService
    - Agent 1
"""

from src.models.meetings import Meeting
from src.models.conflict_result import (
    ConflictResult,
)


class ConflictService:
    """
    Meeting conflict detection service.
    """

    @staticmethod
    def _is_overlap(
        meeting: Meeting,
        existing: Meeting,
    ) -> bool:
        """
        Determine whether two meetings overlap.
        """

        return (
            meeting.start_time
            < existing.end_time
        ) and (
            meeting.end_time
            > existing.start_time
        )

    @staticmethod
    def _calculate_overlap_minutes(
        meeting: Meeting,
        existing: Meeting,
    ) -> int:
        """
        Calculate overlap duration.
        """

        overlap_start = max(
            meeting.start_time,
            existing.start_time,
        )

        overlap_end = min(
            meeting.end_time,
            existing.end_time,
        )

        return int(
            (
                overlap_end
                - overlap_start
            ).total_seconds()
            / 60
        )

    @staticmethod
    def _get_conflict_severity(
        overlap_minutes: int,
    ) -> str:
        """
        Classify conflict severity.
        """

        if overlap_minutes >= 60:
            return "HIGH"

        if overlap_minutes >= 30:
            return "MEDIUM"

        return "LOW"

    @staticmethod
    def get_conflicting_meeting(
        meeting: Meeting,
        existing_meetings: list[Meeting],
    ) -> Meeting | None:
        """
        Return first conflicting meeting.
        """

        for existing in existing_meetings:

            if (
                ConflictService
                ._is_overlap(
                    meeting,
                    existing,
                )
            ):
                return existing

        return None

    @staticmethod
    def detect_conflict(
        meeting: Meeting,
        existing_meetings: list[Meeting],
    ) -> ConflictResult:
        """
        Detect first scheduling conflict.
        """

        conflicting_meeting = (
            ConflictService
            .get_conflicting_meeting(
                meeting,
                existing_meetings,
            )
        )

        if not conflicting_meeting:

            return ConflictResult(
                has_conflict=False,
                primary_meeting_id=(
                    meeting.event_id
                    or "UNKNOWN"
                ),
            )

        overlap_minutes = (
            ConflictService
            ._calculate_overlap_minutes(
                meeting,
                conflicting_meeting,
            )
        )

        severity = (
            ConflictService
            ._get_conflict_severity(
                overlap_minutes,
            )
        )

        return ConflictResult(
            has_conflict=True,
            primary_meeting_id=(
                meeting.event_id
                or "UNKNOWN"
            ),
            conflicting_meeting_id=(
                conflicting_meeting.event_id
            ),
            overlap_minutes=(
                overlap_minutes
            ),
            conflict_reason=(
                f"Overlap with "
                f"{conflicting_meeting.subject}"
            ),
            conflict_severity=(
                severity
            ),
            protected_conflict=(
                conflicting_meeting
                .is_protected
            ),
            ceo_mandatory_conflict=(
                conflicting_meeting
                .requires_ceo
            ),
        )

    @staticmethod
    def detect_all_conflicts(
        meetings: list[Meeting],
    ) -> list[ConflictResult]:
        """
        Detect all conflicts across
        a collection of meetings.
        """

        results: list[
            ConflictResult
        ] = []

        total = len(meetings)

        for i in range(total):

            current = meetings[i]

            others = (
                meetings[:i]
                + meetings[i + 1:]
            )

            result = (
                ConflictService
                .detect_conflict(
                    current,
                    others,
                )
            )

            if result.has_conflict:
                results.append(result)

        return results

    @staticmethod
    def calculate_conflict_count(
        meetings: list[Meeting],
    ) -> int:
        """
        Return total conflicts.
        """

        return len(
            ConflictService
            .detect_all_conflicts(
                meetings,
            )
        )

    @staticmethod
    def has_protected_conflict(
        meeting: Meeting,
        existing_meetings: list[Meeting],
    ) -> bool:
        """
        Determine if conflict involves
        a protected commitment.
        """

        for existing in existing_meetings:

            if (
                ConflictService
                ._is_overlap(
                    meeting,
                    existing,
                )
            ) and (
                existing.is_protected
            ):
                return True

        return False

    @staticmethod
    def has_ceo_mandatory_conflict(
        meeting: Meeting,
        existing_meetings: list[Meeting],
    ) -> bool:
        """
        Determine if conflict involves
        CEO mandatory meeting.
        """

        for existing in existing_meetings:

            if (
                ConflictService
                ._is_overlap(
                    meeting,
                    existing,
                )
            ) and (
                existing.requires_ceo
            ):
                return True

        return False