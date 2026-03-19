"""Generic agent interface. Plug in any backend (OpenAI, etc.) via create_agent."""

from agent.base import BaseAgent
from agent.backends import GenericAgent, OpenAIAgent

__all__ = ["BaseAgent", "GenericAgent", "OpenAIAgent", "create_agent", "register_backend"]

_BACKENDS: dict[str, type[BaseAgent]] = {"generic": GenericAgent, "openai": OpenAIAgent}


def create_agent(backend: str = "generic", **kwargs) -> BaseAgent:
    """Create an agent by backend name. Register new backends in _BACKENDS."""
    key = backend.lower().strip()
    if key not in _BACKENDS:
        raise ValueError(f"Unknown backend: {key}. Available: {list(_BACKENDS)}")
    return _BACKENDS[key](**kwargs)


def register_backend(name: str, agent_class: type[BaseAgent]) -> None:
    """Register a custom backend for create_agent."""
    _BACKENDS[name.lower().strip()] = agent_class
