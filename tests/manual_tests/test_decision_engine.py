# tests/manual_test/test_real_outlook_decision.py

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


def test_real_outlook_decision():

    print("\n" + "=" * 80)
    print("REAL OUTLOOK DECISION TEST")
    print("=" * 80)

    graph_service = GraphService()

    print("\nAuthenticating with Microsoft Graph...")
    print("Browser login may open.")

    events = (
        graph_service.get_today_events()
    )

    print(
        f"\nEvents Found: "
        f"{len(events)}"
    )

    if not events:

        print(
            "\nNo calendar events found."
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

        print(
            f"Subject: "
            f"{event.get('subject')}"
        )

        # ======================================
        # Graph Event -> Meeting
        # ======================================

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

        # ======================================
        # Priority
        # ======================================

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

        # ======================================
        # Decision
        # ======================================

        response = (
            DecisionService
            .evaluate(
                meeting=meeting,
                priority_score=priority,
            )
        )

        print("\nDECISION")

        print(
            f"Action: "
            f"{response.action}"
        )

        print(
            f"Reason: "
            f"{response.decision_reason}"
        )

        print("\nFULL RESPONSE")

        print(
            response.model_dump_json(
                indent=4
            )
        )


if __name__ == "__main__":

    test_real_outlook_decision()