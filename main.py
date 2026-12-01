#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting.

Entrypoint for make.fun competition
u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334.

Runs with no arguments, exits 0, and writes the excuse — one line of
text — to excuse.txt in the output directory (MAKEFUN_OUTPUT_DIR, or
/output by default). Fully deterministic: the same line every run.
"""

import os
import sys

EXCUSE = (
    "Sorry I missed the meeting \u2014 I was stuck in a meeting "
    "about the meeting, and it ran over."
)


def main() -> int:
    # The deliverable is exactly one line of text: guard the contract.
    assert "\n" not in EXCUSE and EXCUSE.strip(), "excuse must be one line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "excuse.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")
    os.chmod(path, 0o644)
    print(EXCUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
