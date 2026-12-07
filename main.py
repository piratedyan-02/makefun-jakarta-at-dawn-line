#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "Jakarta at Dawn: One Line"
($2, https://make.fun/bounty/u-goldbars-jakarta-at-dawn-one-line-f674b731),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: most vivid, specific line about Jakarta at dawn wins; judge compares lines pairwise against a published brief.
"""

import os
from pathlib import Path

LINE = (
    "Dawn in Jakarta smells of rain on hot asphalt and kopi tubruk, while the sky over Monas turns gold before the traffic does."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
