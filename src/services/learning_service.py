from src.providers.learning.learning_provider import LearningProvider

class LearningService:
    def __init__(self, provider: LearningProvider):
        self.provider = provider

    def train_persona(self) -> dict:
        return self.provider.train_persona()

    def get_learning_report(self) -> dict:
        return self.provider.get_learning_report()
