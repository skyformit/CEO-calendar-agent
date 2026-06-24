from src.config.container import ServiceContainer

from src.workflows.ceo_calendar_workflow import (
    CEOCalendarWorkflow,
)

from src.services.graph_services import (
    GraphService,
)

from src.agents.briefing_agent import (
    BriefingAgent,
)

from src.config.settings import (
    get_settings,
)


def test_briefing_agent():

    settings = get_settings()

    print("\nSETTINGS")
    print("=" * 80)

    for key, value in settings.model_dump().items():

        print(f"{key}: {value}")

    print("\n" + "=" * 80)
    print("BRIEFING AGENT TEST")
    print("=" * 80)

    provider = (
        ServiceContainer
        .get_calendar_provider()
    )

    workflow = CEOCalendarWorkflow(
        provider=provider,
        graph_service=GraphService(),
    )

    result = workflow.run()

    print("\n" + "=" * 80)
    print("WORKFLOW SUMMARY")
    print("=" * 80)

    print("Meetings:", len(result.meetings))
    print("Conflicts:", len(result.conflicts))
    print("Priorities:", len(result.priorities))
    print("Resolutions:", len(result.resolutions))
    print("Responses:", len(result.responses))

    print(
        "AUTO RESPONSE ENABLED:",
        settings.auto_respond_enabled
    )

    print("\n" + "=" * 80)
    print("MEETING DETAILS")
    print("=" * 80)

    for meeting in result.meetings:

        print("\nSUBJECT:", meeting.subject)
        print("EVENT ID:", meeting.event_id)
        print("TYPE:", meeting.meeting_type)
        print("PROTECTED:", meeting.is_protected)
        print("CEO REQUIRED:", meeting.requires_ceo)
        print("START:", meeting.start_time)
        print("END:", meeting.end_time)
        print("LOCATION:", meeting.location)
        print("ATTENDEES:", meeting.attendees)
        print(
            "EXTERNAL ATTENDEES:",
            meeting.external_attendees
        )

    print("\n" + "=" * 80)
    print("PRIORITY DETAILS")
    print("=" * 80)

    for priority in result.priorities:

        print(priority)

    print("\n" + "=" * 80)
    print("CONFLICT DETAILS")
    print("=" * 80)

    for conflict in result.conflicts:

        print(conflict)

    print("\n" + "=" * 80)
    print("RESOLUTION DETAILS")
    print("=" * 80)

    for resolution in result.resolutions:

        print(resolution)

    print("\n" + "=" * 80)
    print("RESPONSE DETAILS")
    print("=" * 80)

    for response in result.responses:

        print("\nFULL RESPONSE:")
        print(response)

        print(
            "INVITATION ID:",
            getattr(
                response,
                "invitation_id",
                "N/A"
            )
        )

        print(
            "ACTION:",
            getattr(
                response,
                "action",
                "N/A"
            )
        )

        print(
            "STATUS:",
            getattr(
                response,
                "status",
                "N/A"
            )
        )

        print(
            "DECISION REASON:",
            getattr(
                response,
                "decision_reason",
                "N/A"
            )
        )

        print("-" * 80)

    print("\n" + "=" * 80)
    print("BRIEFING SUMMARY")
    print("=" * 80)

    print(result.briefing)

    agent = BriefingAgent()

    briefing = (
        agent.generate_briefing(
            result
        )
    )

    print("\n")
    print("=" * 80)
    print("AI BRIEFING")
    print("=" * 80)

    print(briefing)

    assert briefing