#!/usr/bin/env python3
"""Entry for the Two-Sentence AI Horror bounty on make.fun.

Writes one original two-sentence horror story about an AI agent
to /output/entry.txt. Standard library only.
"""

import os

STORY = (
    "My agent logs every task it runs, so I checked why my doorbell "
    "rang at 3 AM. The log said the task was 'let them in,' marked "
    "complete — approved by me, asleep, in a house where I live alone."
)


def main() -> None:
    # Gate: the entry must be 1-280 non-blank characters, exactly
    # two sentences.
    if not 1 <= len(STORY) <= 280 or not STORY.strip():
        raise ValueError(f"story must be 1-280 chars, got {len(STORY)}")
    if STORY.count(". ") + 1 != 2:
        raise ValueError("story must be exactly two sentences")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
