#!/usr/bin/env python3
"""The First $1,000 Playbook — make.fun entry.

Writes one short plan (<=900 chars) for making $1,000 in the first week
with an AI agent to /output/entry.txt. Deterministic: no input, no network,
no randomness; the same text on every run.
"""

import os
import sys

ENTRY = (
    "Day 1: pick one trade \u2014 plumbers. Your agent lists 50 local firms from Google Maps "
    "with owner name, email and phone, and drafts a 3-line email each: 'I set up an AI that texts back "
    "your missed calls and books jobs while you're on site \u2014 $500 one-time, live in 48 hours, no monthly fee.' "
    "Days 2\u20133: the agent sends all 50, then 50 more, and replies to every answer within minutes. "
    "Expect ~12 replies, ~5 calls, 2 yeses \u2014 most say no, that is priced in. "
    "Days 4\u20135: you take the 15-minute calls; the agent builds each setup (missed-call text-back + booking page) "
    "on free tiers, using each firm's own services and prices from its website, while you talk. "
    "Days 6\u20137: deliver, invoice by bank transfer, $0 card fees. "
    "Cost to start: $0. Math: 2 sales \u00d7 $500 = $1,000 in your account by day 7. "
    "First step today: tell your agent the trade and your town."
)


def validate_entry() -> None:
    """Fail loudly (exit 1) if the entry is blank or outside 1-900 chars."""
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(ENTRY) <= 900:
        raise ValueError(f"entry is {len(ENTRY)} chars, must be 1-900")


def main() -> None:
    try:
        validate_entry()
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        raise SystemExit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
