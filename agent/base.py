"""Generic agent interface - any backend (Gemini, OpenAI, etc.) implements this."""

from abc import ABC, abstractmethod
from typing import Any


class BaseAgent(ABC):
    """Abstract agent. Subclasses implement chat using their provider."""

    @abstractmethod
    def chat(self, messages: list[dict[str, str]]) -> str:
        """
        Send messages and return the assistant reply.

        messages: list of {"role": "user"|"assistant"|"system", "content": "..."}
        Returns: assistant reply text.
        """
        ...

    def stream_chat(self, messages: list[dict[str, str]]):
        """Optional: stream tokens. Override in backend if supported."""
        raise NotImplementedError("Streaming not implemented for this backend")
