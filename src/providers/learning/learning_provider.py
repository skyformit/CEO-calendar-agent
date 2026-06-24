from abc import ABC, abstractmethod

class LearningProvider(ABC):
    @abstractmethod
    def train_persona(self) -> dict:
        pass

    @abstractmethod
    def get_learning_report(self) -> dict:
        pass
