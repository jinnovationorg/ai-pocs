# Generic AI Agent

One interface, any provider. The **generic** backend (LiteLLM) works with OpenAI, Gemini, Anthropic, and 100+ others—no provider-specific code.

## Setup

```bash
pip install -r requirements.txt
```

Set the API key for the provider you use (LiteLLM reads standard env vars):

```bash
export OPENAI_API_KEY=your_key    # for openai/... models
export GEMINI_API_KEY=your_key    # for gemini/... models
export ANTHROPIC_API_KEY=your_key # for anthropic/... models
```

## Run chat

Default is the generic backend (OpenAI model). Switch provider with `AGENT_MODEL`:

```bash
python chat.py
# Gemini
AGENT_MODEL=gemini/gemini-2.0-flash python chat.py
# OpenAI (explicit)
AGENT_MODEL=openai/gpt-4o python chat.py
# Anthropic
AGENT_MODEL=anthropic/claude-3-5-sonnet-20241022 python chat.py
```

Or use the dedicated OpenAI backend (no LiteLLM):

```bash
AGENT_BACKEND=openai AGENT_MODEL=gpt-4o python chat.py
```

## Use in code

```python
from agent import create_agent

# Generic: one implementation for any provider (default)
agent = create_agent("generic", model="openai/gpt-4o-mini")
agent = create_agent("generic", model="gemini/gemini-2.0-flash")
agent = create_agent("generic", model="anthropic/claude-3-5-sonnet-20241022")

messages = [{"role": "user", "content": "Hello!"}]
reply = agent.chat(messages)
print(reply)
```

Dedicated OpenAI backend:

```python
agent = create_agent("openai", model="gpt-4o")
```

Message format: list of `{"role": "user"|"assistant"|"system", "content": "..."}`.

## Add a custom backend

1. Subclass `BaseAgent` and implement `chat(messages) -> str`.
2. Register: `from agent import register_backend; register_backend("name", YourAgentClass)`.
