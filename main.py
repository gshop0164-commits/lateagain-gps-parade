#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes a single funny, believable excuse for arriving late to
/output/entry.txt (one sentence, under 140 characters).
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 my GPS rerouted me through a parade, a wedding, "
    "and a flash mob that, frankly, had better choreography than my morning."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
