#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes a single excuse line to /output/entry.txt (1-180 UTF-8 chars).
"""

import os

ENTRY = (
    "Our deploy bot pushed the hotfix at 3:04 a.m., restarted all 14 payment "
    "pods at once, and told the on-call engineer the downtime was a "
    "scheduled feature rollout."
)


def main() -> None:
    text = ENTRY.strip()
    chars = len(text)
    words = len(text.split())
    print(f"entry: {text}")
    print(f"chars: {chars} (gate 1-180)")
    print(f"words: {words}")
    assert 1 <= chars <= 180, f"entry is {chars} chars, outside the 1-180 gate"
    assert text and not text.isspace(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print("wrote /output/entry.txt")


if __name__ == "__main__":
    main()
