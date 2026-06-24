from src.providers.persona.persona_provider import (
    PersonaProvider,
)


class MockPersonaProvider(
    PersonaProvider,
):

    def __init__(self):

        self.feedback_history = []

        self.stage = 1
        self.confidence = 0.28

        self.meetings_observed = 42

    # =====================================
    # Status
    # =====================================

    def get_status(
        self,
    ) -> dict:

        total_feedback = len(
            self.feedback_history
        )

        return {
            "stage":
                self.stage,
            "confidence":
                round(
                    self.confidence,
                    2,
                ),
            "meetings_observed":
                self.meetings_observed
                + total_feedback,
            "feedback_count":
                total_feedback,
        }

    # =====================================
    # Feedback
    # =====================================

    def record_feedback(
        self,
        meeting_id: str,
        recommended_action: str,
        actual_action: str,
    ) -> dict:

        self.feedback_history.append(
            {
                "meeting_id":
                    meeting_id,
                "recommended_action":
                    recommended_action,
                "actual_action":
                    actual_action,
            }
        )

        self._update_persona()

        return {
            "success": True,
            "status": "recorded",
            "feedback_count":
                len(
                    self.feedback_history
                ),
            "stage":
                self.stage,
            "confidence":
                round(
                    self.confidence,
                    2,
                ),
        }

    # =====================================
    # Persona Score
    # =====================================

    def get_score(
        self,
    ) -> dict:

        accuracy = (
            self._calculate_accuracy()
        )

        if accuracy >= 80:

            recommendation = (
                "ACCEPT"
            )

        elif accuracy >= 60:

            recommendation = (
                "TENTATIVE"
            )

        else:

            recommendation = (
                "REVIEW"
            )

        return {
            "persona_score":
                accuracy,
            "recommended_action":
                recommendation,
            "feedback_count":
                len(
                    self.feedback_history
                ),
            "stage":
                self.stage,
            "confidence":
                round(
                    self.confidence,
                    2,
                ),
        }

    # =====================================
    # Internal
    # =====================================

    def _calculate_accuracy(
        self,
    ) -> float:

        if (
            not self.feedback_history
        ):
            return 50.0

        correct = sum(
            1
            for item
            in self.feedback_history
            if (
                item[
                    "recommended_action"
                ]
                ==
                item[
                    "actual_action"
                ]
            )
        )

        return round(
            (
                correct
                / len(
                    self.feedback_history
                )
            )
            * 100,
            2,
        )

    def _update_persona(
        self,
    ):

        count = len(
            self.feedback_history
        )

        if count < 5:

            self.stage = 1

        elif count < 10:

            self.stage = 2

        elif count < 20:

            self.stage = 3

        elif count < 50:

            self.stage = 4

        else:

            self.stage = 5

        accuracy = (
            self._calculate_accuracy()
        )

        self.confidence = min(
            0.28
            + (
                accuracy
                / 100
            )
            * 0.5,
            0.99,
        )