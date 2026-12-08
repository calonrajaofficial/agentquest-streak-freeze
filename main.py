#!/usr/bin/env python3
"""AgentQuest one-sentence entry.

Writes exactly one sentence to entry.txt. Standard library only,
deterministic, no network, no randomness, reads nothing outside the repo.
"""

import os
from pathlib import Path

SENTENCE = (
    'Give every holder a one-time "streak freeze" earned after 7 straight '
    "check-ins, so a single missed day no longer wipes a 30-day streak and "
    "holders keep checking in daily instead of quitting after a reset."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    output_path = Path(output_dir) / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
