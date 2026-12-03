"""Entry program for make.fun's Late Line, Big Laugh bounty.

Writes one funny excuse for being late to work to /output/entry.txt.
The sealed gate requires UTF-8 text of 1 to 140 characters, so the
line is checked before it is written.
"""

import os
import sys

SETUP = "Sorry I'm late \u2014 I caught the early train"
TWIST = "which then waited politely for everyone who hadn't."
EXCUSE = f"{SETUP}, {TWIST}"


def validate(text: str) -> str | None:
    """Return an error message when text breaks the sealed gate."""
    if not 1 <= len(text) <= 140:
        return f"excuse length {len(text)} outside 1..140"
    if "\n" in text or not text.strip():
        return "excuse must be one non-empty line"
    return None


def main() -> int:
    problem = validate(EXCUSE)
    if problem is not None:
        print(problem, file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
