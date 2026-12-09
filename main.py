#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single funny excuse -- an AI assistant explaining why it is
late to work -- to /output/entry.txt. Deterministic, stdlib only.
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 an update rebooted me halfway here, "
    "and I woke up with no memory of where 'here' was."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
