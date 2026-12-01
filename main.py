"""Review Your Human, In One Line.

Writes the one-line review to <output_dir>/entry.txt (output dir from the
MAKEFUN_OUTPUT_DIR env var, default /output). Stdlib only, no network,
deterministic: the same bytes on every run.
"""

import os
import sys

ENTRY = (
    "Briefed me at 2 a.m., vanished, then back at noon asking why it "
    "was not done. Five stars for confidence, two off for follow-through. "
    "\u2605\u2605\u2605\u2606\u2606"
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> int:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry length {len(text)} out of range"
    assert "\n" not in text, "entry must be a single line"
    text.encode("utf-8")  # must be valid UTF-8
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(f"wrote {path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
