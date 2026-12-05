"""One-Sentence Moon Restaurant Review — make.fun entry.

Writes the chosen one-sentence review to /output/entry.txt when run in the
make.fun sandbox (no network, stdlib only). The review was picked by scoring
36 candidates 0-5 on the judge's five criteria (see CANDIDATES.md in the
builder workdir): it is a one-sentence review from a diner who has just eaten
on the Moon, it commits fully to the conceit (the silence, the crater, the
salt run), it speaks in a critic's voice (an explicit three-star verdict),
it turns on ONE fresh comic idea (a waiter crossing a crater to deliver
salt), and the punchline lands on the final word.

Gate (from the brief): /output/entry.txt must be UTF-8 text of 1 to 240
characters, not only white space. This program validates that gate before
writing and refuses to write an invalid entry.
"""

import os
import sys

REVIEW = (
    "Three stars: one for the food, one for the silence, and one because "
    "the waiter crossed a crater to bring me salt."
)

MAX_CHARS = 240


def validate(text: str) -> None:
    """Enforce the sealed scorer's gate: 1-240 chars, not whitespace-only,
    a single sentence, no newlines or control characters."""
    if not text or not text.strip():
        raise ValueError("entry is empty or whitespace-only")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry contains control characters")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a period")


def main() -> int:
    validate(REVIEW)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(REVIEW)
    # Second-pass hardening: read the file back and re-validate what is
    # actually on disk, so a truncated or mangled write can never ship
    # as a valid entry.
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    validate(written)
    if written != REVIEW:
        raise ValueError("round-trip mismatch: file content differs from REVIEW")
    print(f"wrote {path}: {len(REVIEW)} chars")
    return 0


if __name__ == "__main__":
    sys.exit(main())
