from src.services.priority_services import PriorityService
from src.services.conflict_services import ConflictService
from src.services.decision_services import DecisionService


class InvitationResponseWorkflow:
    """
    Process a new calendar invitation and determine
    the recommended response.
    """

    def __init__(self):

        self.priority_service = PriorityService()
        self.conflict_service = ConflictService()
        self.decision_service = DecisionService()

    def process_invitation(
        self,
        meeting,
        existing_meetings,
    ):

        # -----------------------------------------
        # Priority Calculation
        # -----------------------------------------

        priority_score = (
            self.priority_service.calculate_priority(
                meeting
            )
        )

        # -----------------------------------------
        # Conflict Detection
        # -----------------------------------------

        all_meetings = existing_meetings + [meeting]

        conflicts = (
            self.conflict_service.detect_all_conflicts(
                all_meetings
            )
        )

        meeting_conflict = next(
            (
                conflict
                for conflict in conflicts
                if conflict.primary_meeting_id
                == meeting.event_id
            ),
            None,
        )

        # -----------------------------------------
        # Decision Engine
        # -----------------------------------------

        response = (
            self.decision_service.evaluate(
                meeting=meeting,
                priority_score=priority_score,
                conflict_result=meeting_conflict,
            )
        )

        return response