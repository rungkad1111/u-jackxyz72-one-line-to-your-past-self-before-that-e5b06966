"""One Line to Your Past Self Before That Trade — entry program.

Writes a single line, addressed to the entrant's past self moments before
the trade they regret most, to /output/entry.txt (or the directory named by
MAKEFUN_OUTPUT_DIR).

The line: a warning not to panic-sell 2 BTC at $3,850 on Black Thursday
(March 12, 2020) — thirteen months later they would cost $58,000 to buy
back, and the ~$108,000 difference gets called tuition. 147 characters,
one line, well inside the sealed gate's 1–280 characters.

Deterministic, stdlib only, no network, no input files.
"""

import os
import sys

LINE = (
    "Past me, don't panic-sell your 2 BTC at $3,850 on March 12 — "
    "thirteen months later you'll buy them back at $58,000 and call "
    "the difference tuition."
)

# The sealed gate accepts only a single line of 1-280 UTF-8 characters,
# not only white space. Refuse to write anything that would fail it
# rather than emit a bad entry.
assert "\n" not in LINE, "entry must be exactly one line"
assert LINE.strip(), "entry must not be only white space"
assert 1 <= len(LINE) <= 280, "entry must be 1-280 characters"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
