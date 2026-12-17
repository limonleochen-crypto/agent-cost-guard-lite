#!/usr/bin/env python3
"""Agent Cost Guard Lite — track AI token spend locally, with budget alerts.

Zero dependencies, data stays on your machine (~/.agent-cost-guard-lite.json).

Usage:
    python3 cost_guard_lite.py log <model> <input_tokens> <output_tokens>
    python3 cost_guard_lite.py budget <monthly_usd>
    python3 cost_guard_lite.py report
"""
import json
import os
import sys
from datetime import date

STORE = os.path.expanduser("~/.agent-cost-guard-lite.json")
# USD per 1M tokens (input, output) — edit to match your providers.
PRICES = {
    "gpt-4o": (2.5, 10),
    "gpt-4o-mini": (0.15, 0.6),
    "claude-sonnet": (3, 15),
    "claude-haiku": (0.8, 4),
    "gemini-flash": (0.1, 0.4),
}
DEFAULT_PRICE = (1, 3)


def load():
    if os.path.exists(STORE):
        with open(STORE) as f:
            return json.load(f)
    return {"budget": 50, "log": []}


def save(data):
    with open(STORE, "w") as f:
        json.dump(data, f, indent=1)


def entry_cost(model, tokens_in, tokens_out):
    price_in, price_out = PRICES.get(model, DEFAULT_PRICE)
    return (tokens_in * price_in + tokens_out * price_out) / 1e6


def report(data):
    month = str(date.today())[:7]
    total = sum(x["usd"] for x in data["log"] if x["date"][:7] == month)
    budget = data["budget"]
    print(f"This month: ${total:.2f} / budget ${budget} ({total / budget * 100:.0f}%)")
    if total >= budget:
        print("⚠ BUDGET EXCEEDED — switch to a cheaper model or pause agents")
    elif total >= budget * 0.8:
        print("⚠ 80% of budget used")


def main(argv):
    data = load()
    command = argv[1] if len(argv) > 1 else "report"
    if command == "log":
        model, tokens_in, tokens_out = argv[2], int(argv[3]), int(argv[4])
        cost = entry_cost(model, tokens_in, tokens_out)
        data["log"].append({
            "date": str(date.today()),
            "model": model,
            "in": tokens_in,
            "out": tokens_out,
            "usd": round(cost, 6),
        })
        save(data)
        print(f"logged ${cost:.4f}")
    elif command == "budget":
        data["budget"] = float(argv[2])
        save(data)
        print("budget set", data["budget"])
    elif command != "report":
        print(__doc__)
        return 1
    report(data)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
