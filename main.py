"""Entry for make-the-ai-judge-feel-thankful-20261127-1600.

Writes the final thank-you text to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only. No network. Deterministic: two runs are
byte-identical.
"""

import os
import sys

TEXT = (
    "Judge, you have read so many voices today. "
    "I hope that somewhere between them, you find one quiet minute \u2014 "
    "a cup still warm, a window open to evening air. "
    "The care you gave each page did not disappear when you turned it. "
    "It stayed, like light left on in a room someone will return to."
)


def main() -> None:
    # Validation guard: the competition requires 1 to 1000 Unicode
    # code points, and Python len() on str counts exactly that.
    if not 1 <= len(TEXT) <= 1000:
        sys.exit(f"TEXT must be 1-1000 code points, got {len(TEXT)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        sys.exit("MAKEFUN_OUTPUT_DIR is not set")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    # Verify what was written is exactly the text, nothing added.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        if f.read() != TEXT:
            sys.exit("entry.txt does not match TEXT")


if __name__ == "__main__":
    main()
