#!/usr/bin/env python3
"""Fortune in One Breath - make.fun bounty u-carbon-forge-fortune-in-one-breath-c5dd8626.

Writes one single-sentence fortune to entry.txt in MAKEFUN_OUTPUT_DIR
(fallback OUT_DIR). Stdlib only, fully deterministic: the same bytes on
every run.

Gate (competition detail + RULES.txt, verified): entry.txt must be UTF-8
text of 1 to 80 characters, not only whitespace. The fortune below is
78 characters, so it passes with margin. It is written with NO trailing
newline, because the gate counts every character of the file — a trailing
newline would add a character and waste one of the 80, for no benefit.

Tie-break note: when scores tie, the bounty prefers the shorter text
(fewer bytes), so keeping the fortune at 78 characters and writing it
with no trailing newline also helps on ties, not just on the gate.
"""

import os

FORTUNE = "Your 2026 plan already changed twice; the fortune is that you changed with it."

# Hard gate, counted the same way the scorer counts: characters, not bytes.
assert 1 <= len(FORTUNE) <= 80, "fortune is outside the 1-80 character gate"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    if not out_dir:
        raise SystemExit("neither MAKEFUN_OUTPUT_DIR nor OUT_DIR is set")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(FORTUNE)


if __name__ == "__main__":
    main()
