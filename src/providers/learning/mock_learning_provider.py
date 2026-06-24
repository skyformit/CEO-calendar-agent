from collections import Counter

from src.providers.learning.learning_provider import (
    LearningProvider,
)


class MockLearningProvider(
    LearningProvider,
):

    def __init__(self):

        # =====================================
        # Persona Metrics
        # =====================================

        self.training_runs = 0
        self.stage = 1
        self.confidence = 0.28

        # =====================================
        # Learning Metrics
        # =====================================

        self.accepted = 0
        self.declined = 0
        self.overrides = 0

        self.correct_predictions = 0
        self.total_predictions = 0

        # =====================================
        # Preference Learning
        # =====================================

        self.organizers = Counter()
        self.meeting_types = Counter()
        self.meeting_times = Counter()

    # ==========================================
    # Training
    # ==========================================

    def train_persona(
        self,
    ) -> dict:

        print(
            f"Provider Id: {id(self)} | "
            f"Training Runs: {self.training_runs}"
        )
        self.training_runs += 1

        self.stage = self._calculate_stage()

        self.confidence = self._calculate_confidence()

        return {
            "success": True,
            "training_runs":
                self.training_runs,
            "stage":
                self.stage,
            "confidence":
                round(
                    self.confidence,
                    2,
                ),
            "status":
                "training_complete",
        }

    # ==========================================
    # Learning Events
    # ==========================================

    def record_accept(
        self,
        organizer=None,
        meeting_type=None,
        meeting_time=None,
    ):

        self.accepted += 1

        self._record_preferences(
            organizer,
            meeting_type,
            meeting_time,
        )

    def record_decline(
        self,
        organizer=None,
        meeting_type=None,
        meeting_time=None,
    ):

        self.declined += 1

        self._record_preferences(
            organizer,
            meeting_type,
            meeting_time,
        )

    def record_override(self):

        self.overrides += 1

    def record_prediction(
        self,
        recommended_action,
        actual_action,
    ):

        self.total_predictions += 1

        if (
            recommended_action
            == actual_action
        ):
            self.correct_predictions += 1
        else:
            self.overrides += 1

    # ==========================================
    # Preferences
    # ==========================================

    def _record_preferences(
        self,
        organizer,
        meeting_type,
        meeting_time,
    ):

        if organizer:
            self.organizers[
                organizer
            ] += 1

        if meeting_type:
            self.meeting_types[
                meeting_type
            ] += 1

        if meeting_time:
            self.meeting_times[
                meeting_time
            ] += 1

    # ==========================================
    # Calculations
    # ==========================================

    def _calculate_stage(
        self,
    ):

        if self.training_runs < 5:
            return 1

        if self.training_runs < 10:
            return 2

        if self.training_runs < 20:
            return 3

        if self.training_runs < 50:
            return 4

        return 5

    def _calculate_confidence(self):

        base_confidence = 0.28

        return min(
            base_confidence
            + (
                self.training_runs * 0.05
            )
            + (
                self.accuracy / 100
            ) * 0.3,
            0.99,
        )

    @property
    def accuracy(
        self,
    ):

        if (
            self.total_predictions
            == 0
        ):
            return 0.0

        return round(
            (
                self.correct_predictions
                / self.total_predictions
            )
            * 100,
            2,
        )

    @property
    def override_rate(
        self,
    ):

        total_actions = (
            self.accepted
            + self.declined
            + self.overrides
        )

        if total_actions == 0:
            return 0.0

        return round(
            (
                self.overrides
                / total_actions
            )
            * 100,
            2,
        )

    # ==========================================
    # Report
    # ==========================================

    def get_learning_report(
        self,
    ) -> dict:

        return {
            "success": True,
            "training_runs":
                self.training_runs,
            "stage":
                self.stage,
            "confidence":
                round(
                    self.confidence,
                    2,
                ),
            "accepted":
                self.accepted,
            "declined":
                self.declined,
            "overrides":
                self.overrides,
            "accuracy":
                self.accuracy,
            "override_rate":
                self.override_rate,
            "preferred_organizer":
                self._get_top(
                    self.organizers
                ),
            "preferred_meeting_type":
                self._get_top(
                    self.meeting_types
                ),
            "preferred_time":
                self._get_top(
                    self.meeting_times
                ),
            "insights":
                self._generate_insights(),
        }

    # ==========================================
    # Helpers
    # ==========================================

    def _get_top(
        self,
        counter,
    ):

        if not counter:
            return None

        return counter.most_common(
            1
        )[0][0]

    def _generate_insights(self):

        insights = []

        if self.training_runs == 0:

            insights.append(
                "No training data available yet."
            )

        elif self.training_runs < 10:

            insights.append(
                "Persona is currently learning user behavior."
            )

        elif self.training_runs < 20:

            insights.append(
                "Persona has reached intermediate maturity."
            )

        else:

            insights.append(
                f"Persona operating at Stage {self.stage}."
            )

        if self.accepted > self.declined:

            insights.append(
                "CEO tends to accept more meetings than decline."
            )

        if self.declined > self.accepted:

            insights.append(
                "CEO tends to decline more meetings than accept."
            )

        if self.overrides > 0:

            insights.append(
                f"Override rate is {self.override_rate}%."
            )

        top_type = self._get_top(
            self.meeting_types
        )

        if top_type:

            insights.append(
                f"Most frequent meeting type is {top_type}."
            )

        top_organizer = self._get_top(
            self.organizers
        )

        if top_organizer:

            insights.append(
                f"Most frequent organizer is {top_organizer}."
            )

        return insights