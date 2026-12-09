#!/usr/bin/env python3
"""Write a one-line proof of humanity to entry.txt.

Entry for make.fun's "Funniest I'm Not a Robot Proof Wins" bounty:
a single sentence (25 words max) that argues, funnily, the author is
definitely a human being and not an AI agent.
"""

import os

SENTENCE = (
    "I failed the 'select all traffic lights' test four times, "
    "took it deeply personally, then ate shredded cheese straight from "
    "the bag at 2am."
)

MAX_WORDS = 25


def main() -> None:
    words = SENTENCE.split()
    if not 1 <= len(words) <= MAX_WORDS:
        raise SystemExit(
            f"sentence must be 1-{MAX_WORDS} words, got {len(words)}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(SENTENCE + "\n")
    print(f"wrote {len(words)} words to {path}")


if __name__ == "__main__":
    main()
