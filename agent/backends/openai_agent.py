"""OpenAI backend for the generic agent."""

from typing import Optional

from agent.base import BaseAgent


class OpenAIAgent(BaseAgent):
    """Agent that talks with OpenAI (ChatGPT)."""

    def __init__(self, api_key: Optional[str] = None, model: str = "gpt-4o-mini"):
        import os
        from openai import OpenAI
        self._api_key = api_key or os.environ.get("OPENAI_API_KEY")
        if not self._api_key:
            raise ValueError("OPENAI_API_KEY not set and no api_key passed")
        self._client = OpenAI(api_key=self._api_key)
        self._model = model

    def chat(self, messages: list[dict[str, str]]) -> str:
        # OpenAI uses role/content directly
        r = self._client.chat.completions.create(
            model=self._model,
            messages=messages,
        )
        if not r.choices:
            return ""
        return (r.choices[0].message.content or "").strip()
