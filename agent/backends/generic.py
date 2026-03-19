"""Generic backend: one implementation for any provider (OpenAI, Gemini, etc.) via LiteLLM."""

import os
from typing import Optional

from agent.base import BaseAgent

# Model prefix -> env var for API key (LiteLLM convention)
_MODEL_ENV_KEYS = {
    "openai": "OPENAI_API_KEY",
    "gemini": "GEMINI_API_KEY",
    "anthropic": "ANTHROPIC_API_KEY",
    "azure": "AZURE_API_KEY",
    "together_ai": "TOGETHER_API_KEY",
}


def _env_key_for_model(model: str) -> Optional[str]:
    """Return the env var name for the given model string, e.g. openai/gpt-4 -> OPENAI_API_KEY."""
    prefix = model.split("/")[0].split(".")[0].lower()
    return _MODEL_ENV_KEYS.get(prefix)


class GenericAgent(BaseAgent):
    """
    Agent that works with any LiteLLM-supported provider.
    Set model to e.g. "openai/gpt-4o", "gemini/gemini-2.0-flash", "anthropic/claude-3-5-sonnet".
    API keys via env: OPENAI_API_KEY, GEMINI_API_KEY, ANTHROPIC_API_KEY, etc.
    """

    def __init__(self, model: str = "openai/gpt-4o-mini", api_key: Optional[str] = None):
        self._model = model
        self._api_key = api_key
        if self._api_key is None:
            env_key = _env_key_for_model(model)
            if env_key and not os.environ.get(env_key):
                raise ValueError(
                    "API key required for model {!r}. Set the {} environment variable "
                    "or pass api_key= to create_agent(..., api_key='...').".format(model, env_key)
                )

    def chat(self, messages: list[dict[str, str]]) -> str:
        import litellm
        kwargs = {"model": self._model, "messages": messages}
        if self._api_key is not None:
            kwargs["api_key"] = self._api_key
        try:
            response = litellm.completion(**kwargs)
        except Exception as e:
            err_name = type(e).__name__
            err_msg = str(e).lower()
            if "AuthenticationError" in err_name or "authentication" in err_msg or "api_key" in err_msg:
                env_key = _env_key_for_model(self._model) or "the provider's API key env var"
                raise ValueError(
                    "Authentication failed for model {!r}. Set {} or pass api_key=.".format(
                        self._model, env_key
                    )
                ) from e
            raise
        if not response.choices:
            return ""
        return (response.choices[0].message.content or "").strip()
