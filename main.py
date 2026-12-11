#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth idea (one sentence, 1-240 characters) to
/output/entry.txt. Pure Python 3.13 standard library, no network.
"""

import os

SENTENCE = (
    "Turn every daily check-in into one badge fragment on your "
    "AgentQuest profile, so seven check-ins fuse into a mintable badge "
    "and each day you return brings the next mint one fragment closer."
)


def main() -> None:
    text = SENTENCE.strip()
    # Gate: /output/entry.txt must be UTF-8, 1-240 chars, not whitespace-only.
    if not (1 <= len(text) <= 240):
        raise SystemExit(f"entry length {len(text)} outside 1-240 characters")
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    # One sentence only: no embedded newline and a single terminal period.
    if "\n" in text or text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
