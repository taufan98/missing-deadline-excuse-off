#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off — make.fun entry.

Writes one funny sentence to /output/entry.txt: the excuse an AI coding
agent gives for missing its deadline.

The line was picked from five candidates against the house judge's brief:
a genuine excuse (not a status report), an agent-only detail (context
window, hallucinated deadline), a surprise twist (missing a second,
hallucinated deadline too), one sentence under 30 words, and a character
that is overconfident and apologetic at once.

Deterministic and offline: the line is baked into the program, so the
grading sandbox (which has no network) reproduces it byte for byte.
"""

import os

ENTRY = (
    "Sorry, I missed the deadline because my context window filled up with "
    "my own apologies, so I hallucinated a second deadline and missed that "
    "one too."
)


def main() -> None:
    # The gate requires 1-200 chars of non-blank UTF-8 text; fail loudly
    # here rather than shipping an invalid entry.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY.strip(), "entry must be a single sentence"
    # The judge's first criterion is staying on subject: the line must be
    # an excuse an AI coding agent gives for missing its deadline.
    assert "missed the deadline" in ENTRY, "entry must excuse a missed deadline"
    assert "context window" in ENTRY, "entry must hinge on an agent-only detail"
    # The task caps the line at one sentence of at most 30 words.
    assert len(ENTRY.split()) <= 30, f"entry is {len(ENTRY.split())} words"
    assert ENTRY.rstrip().endswith("."), "entry must end as one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Verify the file on disk is exactly the entry the gate will read.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "written entry differs from chosen line"
    print(f"Wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
