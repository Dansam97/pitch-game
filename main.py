"""Pitch a Game in One Line — entry program.

Writes a single game pitch line (<=140 characters) to /output/entry.txt.
Python 3.13 standard library only. Deterministic: same output every run.
"""

import os

ENTRY = (
    "DEAD LETTER OFFICE: a postal clerk in the afterlife sorts letters "
    "from the dead \u2014 each one you open rewrites a living stranger's day."
)


def main() -> None:
    # Gate self-check: mirror the sealed scorer (1-140 UTF-8 chars, not
    # whitespace-only) so a bad edit can never ship silently.
    assert 1 <= len(ENTRY) <= 140, f"entry length {len(ENTRY)} out of gate"
    assert ENTRY.strip(), "entry must not be whitespace-only"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
