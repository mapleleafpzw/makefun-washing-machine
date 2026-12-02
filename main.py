#!/usr/bin/env python3
"""Entry for make.fun bounty: The Funniest Thing Your Washing Machine Would Say.

Writes one short first-person line, in the washing machine's voice, to
/output/entry.txt (UTF-8, 1-280 characters), as the bounty gate requires.
"""

import os

# Revised draft: the first version leaned on the well-worn "sock chose
# freedom" angle. This one gives the machine a grievance and a turn instead:
# it works for free, swallowing excuses and loose change, and the single
# sock it keeps is reframed as a tip it has earned.
ENTRY = (
    "Go ahead, blame me for the missing sock. I rinse out your excuses, "
    "your loose change and last night's regrets for free - the one time "
    "I keep a sock as a tip, suddenly I'm the thief?"
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
