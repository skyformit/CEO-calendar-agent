# tests/manual_tests/test_end_to_end_outlook_workflow.py

from src.services.graph_services import (
    GraphService,
)

from src.services.meeting_mapper import (
    MeetingMapper,
)

from src.services.priority_services import (
    PriorityService,
)

from src.services.decision_services import (
    DecisionService,
)

from src.services.response_service import (
    ResponseService,
)


def test_end_to_end_outlook_workflow():

    print("\n" + "=" * 80)
    print("END TO END OUTLOOK WORKFLOW TEST")
    print("=" * 80)

    graph_service = GraphService()

    response_service = (
        ResponseService()
    )

    print(
        "\nAuthenticating with Microsoft Graph..."
    )

    events = (
        graph_service.get_today_events()
    )

    print(
        f"Events Found: {len(events)}"
    )

    if not events:

        print(
            "\nNo meetings found."
        )

        return

    for index, event in enumerate(
        events,
        start=1,
    ):

        print("\n" + "=" * 80)
        print(
            f"EVENT {index}"
        )
        print("=" * 80)

        # =====================================
        # Graph Event
        # =====================================

        print(
            f"Subject: "
            f"{event.get('subject')}"
        )

        # =====================================
        # Meeting Mapper
        # =====================================

        meeting = (
            MeetingMapper
            .from_graph_event(
                event
            )
        )

        print(
            f"Meeting Type: "
            f"{meeting.meeting_type}"
        )

        print(
            f"Organizer: "
            f"{meeting.organizer}"
        )

        # =====================================
        # Priority Service
        # =====================================

        priority = (
            PriorityService
            .calculate_priority(
                meeting
            )
        )

        print(
            f"Priority Score: "
            f"{priority.score}"
        )

        print(
            f"Priority Level: "
            f"{priority.priority_level}"
        )

        # =====================================
        # Decision Service
        # =====================================

        response = (
            DecisionService
            .evaluate(
                meeting=meeting,
                priority_score=priority,
            )
        )

        print(
            f"Decision: "
            f"{response.action}"
        )

        print(
            f"Reason: "
            f"{response.decision_reason}"
        )

        # =====================================
        # Response Service
        # =====================================

        print("\nExecuting Response...")

        result = (
            response_service
            .execute(
                response
            )
        )

        print(
            f"Execution Result: "
            f"{result}"
        )

        print(
            "\nResponse JSON"
        )

        print(
            response.model_dump_json(
                indent=4
            )
        )

    print("\n" + "=" * 80)
    print("WORKFLOW COMPLETE")
    print("=" * 80)


if __name__ == "__main__":

    test_end_to_end_outlook_workflow()