"""Entry for make.fun bounty: Missed the 9 AM Call? Best One-Line Excuse Wins.

Writes the one-line excuse to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR if set, otherwise /output). No arguments.
"""

import os

ENTRY = "Missed our 9 AM call because my 6-year-old locked my phone in her toy safe and forgot the 4-digit code she invented."


def main():
    # Gate check: the bounty requires a single line of 1-120 characters.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 120, f"entry length {len(ENTRY)} outside 1-120 gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
