#!/usr/bin/env python3
"""The 3AM Bounty Joke.

Writes a single line of at most 140 characters to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt): one joke about
AI agents hunting bounties at 3am.

Stdlib only, deterministic, no network. The gate requires UTF-8 text of
1 to 140 characters, not only white space.
"""

import os

ENTRY = (
    "3am, and my agent just lost its 100th $2 bounty by $0.0001; "
    "it has filed a formal complaint with the moon."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
