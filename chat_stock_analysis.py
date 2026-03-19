#!/usr/bin/env python3
"""Run the agent once with a fixed Indian stock market analysis prompt (no interactive input)."""

import os
import sys

from agent import create_agent

FIXED_PROMPT = """You are an expert Indian stock market analyst with deep knowledge of 
macroeconomic themes, geopolitical events, and sector analysis.
Current global context to consider:
- India-Pakistan / border tensions & defense spending outlook
- Trump 2.0 presidency: tariffs, US-India trade dynamics, dollar strength
- Global supply chain shifts (China+1 strategy benefiting India)
- Oil price volatility (Russia-Ukraine war ongoing impact)
- Any other current geopolitical / macro developments you are aware of
Your task:
1. Identify the TOP 5-8 investment THEMES that are most relevant given 
   the above macro environment for Indian equities right now.
2. For each theme, list 3-5 specific BSE/NSE-listed Indian stocks that 
   are best positioned to benefit. For each stock provide:
   - Company name + ticker symbol (NSE)
   - Why it benefits from this specific theme
   - Key risk to watch
   - Approximate market cap category (Large/Mid/Small cap)
3. Also flag any SECTORS TO AVOID given current conditions and why.
4. Finally, give a brief "portfolio construction" suggestion — how to 
   allocate across these themes for a balanced risk approach.
Important constraints:
- Focus only on fundamentally strong companies (profitable or on path 
  to profitability)
- Prefer stocks with strong domestic revenue insulation where relevant
- Note if a stock is high-risk/speculative
- This is for research purposes; remind me to verify with a SEBI-
  registered advisor before investing.
My investment profile:
- Capital available: ₹100000
- Time horizon: 6 months 
- Risk appetite: Moderate / Aggressive"""


def main():
    backend = os.environ.get("AGENT_BACKEND", "generic").lower()
    model = os.environ.get("AGENT_MODEL", "")
    kwargs = {}
    if model:
        kwargs["model"] = model

    try:
        agent = create_agent(backend=backend, **kwargs)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    messages = [{"role": "user", "content": FIXED_PROMPT}]
    print("Running stock market analysis (one-shot, no input)...\n")
    reply = agent.chat(messages)
    print(reply)


if __name__ == "__main__":
    main()
