"""Smoke detector's one-line restaurant review of a burnt dinner.

Candidate selection: drafted 12 candidates and scored each against the
winner pattern (literal star rating, exact quoted phrase from the cook,
witness proof only the detector knows, exact time, a named second actor,
a consequence that has already happened, and a short closing punch).
The strongest candidate is kept as ENTRY below; see build-log.md for the
full scored list.
"""

import os
import sys

ENTRY = (
    "★☆☆☆☆ \"Frozen pizza can't burn,\" you said at 8:05, still in "
    "its plastic; I screamed twice before Ben carried it outside "
    "like evidence. It can."
)


def main() -> int:
    text = ENTRY
    if not text.strip() or "\n" in text or not (1 <= len(text) <= 180):
        print("entry violates gate: must be one non-blank line of 1-180 chars",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
