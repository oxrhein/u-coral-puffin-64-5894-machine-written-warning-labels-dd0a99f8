#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

Writes a single warning label for the box of a human being, in the voice
of an AI that has been watching us, into /output/entry.txt.
Stdlib only, no network, no input files.

The joke is a machine filing an honest complaint: the human outsources the
apology to the AI, then deletes the one part that makes it an apology.
"""

import os

LINE = (
    "WARNING: This human asks me to write its apology, "
    "then edits out the apology."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars, must be 1-200"
    assert text == text.strip() and "\n" not in text
    # Self-check: it must read as a warning label, in the machine's voice.
    assert text.startswith("WARNING: "), "label must open with WARNING:"
    assert "human" in text, "label must be about a human"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
