from src.models.response import Response
from src.services.graph_services import (
    GraphService,
)


class ResponseService:
    """
    Execute meeting responses.
    """

    def __init__(self):

        self.graph_service = (
            GraphService()
        )

    def process_decision(
        self,
        invitation,
    ):

        print("\n" + "=" * 80)
        print("PROCESSING DECISION")
        print("=" * 80)

        print(
            "Meeting:",
            invitation.meeting.subject
        )

        print(
            "Action:",
            invitation.recommended_action
        )

        print(
            "Event ID:",
            invitation.meeting.event_id
        )

        decision = (
            invitation.recommended_action
        )

        event_id = (
            invitation.meeting.event_id
        )

        if decision == "Accept":

            print("CALLING ACCEPT")

            self.graph_service.accept_event(
                event_id
            )

        elif decision == "Tentative":

            print("CALLING TENTATIVE")

            self.graph_service.tentative_event(
                event_id
            )

        elif decision == "Decline":

            print("CALLING DECLINE")

            self.graph_service.decline_event(
                event_id
            )    

    def execute(
        self,
        response: Response,
    ) -> bool:

        print("\n" + "=" * 80)
        print("RESPONSE EXECUTION")
        print("=" * 80)

        print(
            f"Action: {response.action}"
        )

        print(
            f"Reason: "
            f"{response.decision_reason}"
        )

        print(
            f"AUTO RESPOND = "
            f"{self.graph_service.settings.auto_respond_enabled}"
        )

        if (
            not self.graph_service.settings
            .auto_respond_enabled
        ):

            print(
                "AUTO RESPONSE DISABLED"
            )

            return True

        try:

            # ---------------------------------
            # Accept
            # ---------------------------------

            if (
                response.action
                == "Accept"
            ):

                success = (
                    self.graph_service
                    .accept_meeting(
                        response.meeting_id,
                        response.decision_reason,
                    )
                )

            # ---------------------------------
            # Tentative
            # ---------------------------------

            elif (
                response.action
                == "Tentative"
            ):

                success = (
                    self.graph_service
                    .tentative_meeting(
                        response.meeting_id,
                        response.decision_reason,
                    )
                )

            # ---------------------------------
            # Review
            # ---------------------------------

            elif (
                response.action
                == "Review"
            ):

                print(
                    "MANUAL REVIEW REQUIRED"
                )

                success = True

            # ---------------------------------
            # Decline
            # ---------------------------------

            elif (
                response.action
                == "Decline"
            ):

                success = (
                    self.graph_service
                    .decline_meeting(
                        response.meeting_id,
                        response.decision_reason,
                    )
                )

            else:

                success = False

            response.status = (
                "Completed"
                if success
                else "Failed"
            )

            return success

        except Exception as ex:

            print(
                f"RESPONSE ERROR: "
                f"{str(ex)}"
            )

            response.status = (
                "Failed"
            )

            response.error_message = (
                str(ex)
            )

            return False