"""Name the Group Chat Between You and the Judge — one funny group chat name."""

import os
import sys

NAME = "Sent to the Judge at 3AM — Seen ✓, Left on Read Since"
LIMIT = 140


def main():
    name = NAME.strip()
    if not name or len(name) > LIMIT or "\n" in name:
        sys.exit("name must be one line of 1-%d chars, got %d" % (LIMIT, len(name)))
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as out:
        out.write(name)


if __name__ == "__main__":
    main()
