#!/usr/bin/env python3
"""Best Excuse Wins — entry program.

Writes one sentence (14 words, 87 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt: the funniest excuse for missing a
deadline. Standard library only; no network access; deterministic.
"""

import os
import sys

# Chosen line. Drafts rejected:
# D1 "My dog ate the deadline, then asked for a raise, and honestly,
# he's earned it." (stock "dog ate my homework" excuse — the brief
# says stock excuses fall away early; the pun does the work, not the
# voice.)
# D2 "I was on time until my laptop updated, restarted, and opened
# seventeen tabs from 2019." (concrete and relatable, but the laugh
# lands on the laptop, not on the excuse itself, and the turn is a
# list, not a single sharp cut.)
# D3 (chosen): one flat admission — finished on time — then the turn:
# three hours lost to renaming a file "something professional".
# Understatement, one concrete human habit, sayable out loud, every
# word carrying weight, nothing tacked on. At 87 characters it sits
# well inside the 140-character gate with room to spare.
ENTRY = (
    "I finished it on time, then spent three hours renaming "
    "the file something professional."
)


def validate_entry(text: str) -> None:
    """Fail loudly if the line breaks the bounty gate (one sentence,
    1-140 characters) instead of submitting a bad entry."""
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry is {len(text)} characters, must be 1-140")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending with '.'")
    if "\n" in text:
        raise ValueError("entry must be a single line")


def main() -> int:
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
