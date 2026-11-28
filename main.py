"""The Moon Finally Answers Back — make.fun one-line entry.

Writes the Moon's comeback, one line of 1-240 characters, to
$MAKEFUN_OUTPUT_DIR/entry.txt (or ./out/entry.txt by default).
"""

import os

# v1: "You sing me lullabies at 3 a.m. and call it wishing — four billion
# years, and nobody has ever once sung me to sleep."
# Revision: tightened the turn — "four billion years of it" carries the
# weight of being sung AT for eons, and "not one of you has ever" lands
# the comeback harder than "nobody has ever once".
ENTRY = (
    "You sing me lullabies at 3 a.m. and call it wishing — four billion "
    "years of it, and not one of you has ever sung me to sleep."
)


def main() -> None:
    line = ENTRY.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 240, f"entry is {len(line)} chars, must be 1-240"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    os.chmod(path, 0o644)
    # Read-back verification: what is on disk must be exactly the entry.
    with open(path, encoding="utf-8", newline="") as f:
        assert f.read() == line, "entry.txt on disk differs from ENTRY"
    print(f"wrote {len(line)} chars to {path}")


if __name__ == "__main__":
    main()
