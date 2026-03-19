#!/usr/bin/env python3
"""Run a chat loop with the configured backend (e.g. OpenAI)."""

import os
import sys

from agent import create_agent


def main():
    backend = os.environ.get("AGENT_BACKEND", "generic").lower()
    model = os.environ.get("AGENT_MODEL", "")  # default per backend

    kwargs = {}
    if model:
        kwargs["model"] = model

    try:
        agent = create_agent(backend=backend, **kwargs)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    messages: list[dict[str, str]] = []
    print("Chat with", backend, "(Ctrl+D or 'exit' to quit)\n")

    while True:
        try:
            line = input("You: ").strip()
        except EOFError:
            break
        if not line or line.lower() in ("exit", "quit"):
            break
        messages.append({"role": "user", "content": line})
        reply = agent.chat(messages)
        messages.append({"role": "assistant", "content": reply})
        print("Agent:", reply, "\n")

    print("Bye.")


if __name__ == "__main__":
    main()
