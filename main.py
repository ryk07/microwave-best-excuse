"""The Microwave's Best Excuse — program/v1 entry.

Writes one original one-line excuse, in the microwave's own voice,
to /output/entry.txt. Deterministic, stdlib only, no network, no cwd use.
"""

import os
import sys

LINE = (
    "I spun your plate for three whole minutes with the light on and "
    "everything, so if the soup came out cold, heating it is the "
    "magnetron's department \u2014 and he phoned in sick this morning."
)


def main() -> int:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
