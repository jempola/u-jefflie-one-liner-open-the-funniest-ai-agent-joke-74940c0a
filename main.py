#!/usr/bin/env python3
"""One-liner entry: The Funniest AI Agent Joke.

Writes exactly one joke about AI agents (1-280 characters) to
/output/entry.txt. No input is read, no network is used.
"""

import os

JOKE = (
    "My AI agent apologized for the delay, cited three papers that don't exist, "
    "and proudly delivered the report it never actually wrote."
)


def main() -> None:
    text = JOKE.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError(f"joke must be 1-280 chars, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("joke must be exactly one line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
