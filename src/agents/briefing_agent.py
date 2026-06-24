"""
AI Executive Briefing Agent.
"""

import re
import time

from src.models.workflow_results import WorkflowResult

from openai import AzureOpenAI

from src.config.settings import get_settings


class BriefingAgent:

    def __init__(self):

        self.settings = get_settings()

        self.client = AzureOpenAI(
            api_key=self.settings.openai_api_key,
            api_version="2024-10-21",
            azure_endpoint=self.settings.openai_endpoint,
        )

        self.model = (
            self.settings.openai_deployment
        )

    @staticmethod
    def clean_agenda(
        body_preview: str,
    ) -> str:
        """
        Remove Microsoft Teams boilerplate
        and keep only the business agenda.
        """

        if not body_preview:
            return ""

        teams_markers = [
            "Microsoft Teams meeting",
            "Join on your computer",
            "Click here to join the meeting",
            "Meeting ID:",
            "Passcode:",
            "Download Teams",
            "Join with a video conferencing device",
            "Learn More",
            "Meeting options",
        ]

        agenda = body_preview

        for marker in teams_markers:

            if marker.lower() in agenda.lower():

                marker_index = (
                    agenda.lower().find(
                        marker.lower()
                    )
                )

                agenda = agenda[
                    :marker_index
                ]

                break

        agenda = re.sub(
            r"\s+",
            " ",
            agenda,
        ).strip()

        if len(agenda) > 500:

            agenda = (
                agenda[:500] + "..."
            )

        return agenda

    # ==================================================
    # Context Builder
    # ==================================================
    def _build_context(
        self,
        result: WorkflowResult,
    ) -> str:
        """
        Build compact executive context
        for GPT briefing generation.
        """

        lines = []

        # ==================================================
        # Executive Summary
        # ==================================================

        lines.append(
            f"BRIEFING DATE: "
            f"{result.briefing.briefing_date.strftime('%d-%b-%Y')}"
        )

        lines.append(
            f"TOTAL MEETINGS: "
            f"{len(result.meetings)}"
        )

        lines.append(
            f"CONFLICT COUNT: "
            f"{len(result.conflicts)}"
        )

        lines.append("")

        # ==================================================
        # Meetings
        # ==================================================

        sorted_meetings = sorted(
            result.meetings,
            key=lambda meeting:
                meeting.start_time,
        )

        for index, meeting in enumerate(
            sorted_meetings,
            start=1,
        ):

            lines.append(
                f"MEETING #{index}"
            )

            lines.append(
                f"Subject: "
                f"{meeting.subject}"
            )

            lines.append(
                f"Date: "
                f"{meeting.start_time.strftime('%d-%b-%Y')}"
            )

            lines.append(
                f"Start Time: "
                f"{meeting.start_time.strftime('%I:%M %p')}"
            )

            lines.append(
                f"End Time: "
                f"{meeting.end_time.strftime('%I:%M %p')}"
            )

            duration = int(
                (
                    meeting.end_time
                    - meeting.start_time
                ).total_seconds() / 60
            )

            lines.append(
                f"Duration: "
                f"{duration} minutes"
            )

            lines.append(
                f"Timezone: "
                f"{meeting.timezone}"
            )

            lines.append(
                f"Meeting Type: "
                f"{meeting.meeting_type}"
            )

            lines.append(
                f"Organizer Name: "
                f"{meeting.organizer_name}"
            )

            lines.append(
                f"Organizer Email: "
                f"{meeting.organizer}"
            )

            lines.append(
                f"CEO Required: "
                f"{meeting.requires_ceo}"
            )

            lines.append(
                f"Recurring: "
                f"{meeting.is_recurring}"
            )
            if meeting.recurrence_pattern:

                lines.append(
                    f"Recurrence Pattern: "
                    f"{meeting.recurrence_pattern}"
                )

            lines.append(
                f"Conflict Detected: "
                f"{meeting.has_conflict}"
            )

            if meeting.location:

                lines.append(
                    f"Location: "
                    f"{meeting.location}"
                )

            agenda = self.clean_agenda(
            meeting.body_preview
            )

            lines.append(
                f"Agenda: "
                f"{agenda or 'Not Provided'}"
            )    

            if meeting.external_attendees:

                lines.append(
                    "External Attendees:"
                )

                for attendee in (
                    meeting.external_attendees
                ):

                    lines.append(
                        f"- {attendee}"
                    )

            elif meeting.attendees:

                lines.append(
                    "Attendees:"
                )

                for attendee in (
                    meeting.attendees
                ):

                    lines.append(
                        f"- {attendee}"
                    )

            if meeting.meeting_url:

                lines.append(
                    f"Meeting URL: "
                    f"{meeting.meeting_url}"
                )

            # ==========================================
            # Priority Information
            # ==========================================

            priority = next(
                (
                    p
                    for p
                    in result.priorities
                    if p.meeting_id
                    == meeting.event_id
                ),
                None,
            )

            if priority:

                lines.append(
                    f"Priority Level: "
                    f"{priority.priority_level}"
                )

                lines.append(
                    f"Priority Score: "
                    f"{priority.score}"
                )

                lines.append(
                    f"Priority Recommendation: "
                    f"{priority.recommended_action}"
                )

            # ==========================================
            # Decision Information
            # ==========================================

            response = next(
                (
                    r
                    for r
                    in result.responses
                    if r.meeting_id
                    == meeting.event_id
                ),
                None,
            )

            if response:

                final_action = response.action

                if response.action.lower() == "review":

                    final_action = (
                        "Executive Review Required"
                    )

                lines.append(
                    f"Final Decision: "
                    f"{final_action}"
                )

                lines.append(
                    f"Decision Reason: "
                    f"{response.decision_reason}"
                )

        # ==================================================
        # Conflicts
        # ==================================================

        if result.conflicts:

            lines.append("")
            lines.append("CONFLICTS")
            lines.append("=========")

            for conflict in result.conflicts:

                lines.append(
                    f"Conflict Found: "
                    f"{conflict.has_conflict}"
                )

                lines.append(
                    f"Overlap Minutes: "
                    f"{conflict.overlap_minutes}"
                )

                if (
                    conflict.conflict_reason
                ):

                    lines.append(
                        f"Conflict Reason: "
                        f"{conflict.conflict_reason}"
                    )

                if (
                    conflict.conflict_severity
                ):

                    lines.append(
                        f"Conflict Severity: "
                        f"{conflict.conflict_severity}"
                    )

                lines.append(
                    f"Protected Conflict: "
                    f"{conflict.protected_conflict}"
                )

                lines.append(
                    f"CEO Mandatory Conflict: "
                    f"{conflict.ceo_mandatory_conflict}"
                )

                lines.append("")

        # ==================================================
        # Resolution Results
        # ==================================================

        if result.resolutions:

            lines.append("")
            lines.append("RESOLUTIONS")
            lines.append("===========")

            for resolution in (
                result.resolutions
            ):

                lines.append(
                    f"Winner Score: "
                    f"{resolution.winner_score}"
                )

                lines.append(
                    f"Resolution Reason: "
                    f"{resolution.resolution_reason}"
                )

                lines.append("")

        return "\n".join(lines)   



    # ==================================================
    # Generate Briefing
    # ==================================================

    def generate_briefing(
        self,
        result: WorkflowResult,
    ) -> str:

        context = (
            self._build_context(
                result
            )
        )

        system_prompt = """
            You are an Executive Assistant to the CEO.

            IMPORTANT RULES:

            1. EVERY meeting provided in the context MUST appear in the briefing.
            2. Do NOT omit meetings.
            3. Do NOT merge meetings.
            4. Do NOT hide lower-priority meetings.
            5. Preserve exact:
            - Date
            - Start Time
            - End Time
            - Timezone
            - Organizer
            - External Attendees
            - Recommended Action

            6. If there are 3 meetings, show 3 meetings.
            7. If there are 10 meetings, show 10 meetings.
            8. Never invent dates, attendees, agendas or times.
            9. Use only information supplied in the context.
            10. You MUST output every meeting.
            11. Do not truncate.
            12. If output becomes long, reduce narrative text before omitting meetings.
            13. Meeting Schedule section must always contain every meeting.
            14. When Final Decision is Executive Review Required, emphasize the Final Decision over the Priority Recommendation.

            Output format:

            # Executive Summary

            # Meeting Schedule

            ## Meeting #1
            ...

            ## Meeting #2
            ...

            ## Meeting #3
            ...

            # Conflicts

            # Decisions Required

            # Recommended Actions
            """

        start = time.time()

        response = (
            self.client.chat.completions.create(
                model=self.model,
                temperature=0.1,
                max_tokens=1800,
                messages=[
                    {
                        "role": "system",
                        "content": system_prompt,
                    },
                    {
                        "role": "user",
                        "content": context,
                    },
                ],
            )
        )

        print(
            f"GPT Call Time: "
            f"{round(time.time()-start, 2)}s"
        )

        return (
            response
            .choices[0]
            .message
            .content
        )