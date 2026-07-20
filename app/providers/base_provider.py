from abc import ABC, abstractmethod


class LLMProvider(ABC):

    @abstractmethod
    def generate_response(self, prompt: str) -> str:
        """
        Generate a response from the LLM provider.
        """
        pass