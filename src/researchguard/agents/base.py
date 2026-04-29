from abc import ABC, abstractmethod

class BaseAgent(ABC):
    name = "BaseAgent"

    @abstractmethod
    def run(self, text: str, sections: list[str]):
        raise NotImplementedError
