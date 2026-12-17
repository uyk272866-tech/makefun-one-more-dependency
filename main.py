#!/usr/bin/env python3
"""Just One More Dependency — a one-line make.fun bounty entry.

The joke is the universal developer lie: every "just one more
dependency" is never just one. The package you add arrives with its
own dependency tree in tow — hundreds of transitive packages, each
with its own maintainer, release cycle, and opinions about your
node_modules folder. So the ask is never a single small favor; it is
hundreds of tiny favors, all of which you now depend on forever.

This program writes that one line (1-200 characters, UTF-8) to
/output/entry.txt, falling back to ./output/entry.txt when the
absolute output directory is not writable, and prints it.
"""

import os

LINE = (
    "Just one more dependency — it only drags in 400 transitive ones, "
    "so I'm basically asking for 401 tiny favors."
)


def main() -> None:
    # The gate wants a single line of 1-200 UTF-8 characters; at 110
    # characters the joke lands with room to spare — unlike a fresh
    # node_modules folder after that "one" install finishes.
    assert 1 <= len(LINE) <= 200, f"line length {len(LINE)} out of range"
    assert "\n" not in LINE, "entry must be exactly one line"

    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # Local runs may not be able to create /output; fall back to a
        # relative output directory next to wherever we were launched.
        os.makedirs(os.path.join(".", "output"), exist_ok=True)
        out_path = os.path.join(".", "output", "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")

    print(LINE)


if __name__ == "__main__":
    main()
