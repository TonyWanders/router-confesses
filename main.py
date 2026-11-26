#!/usr/bin/env python3
"""The Router Confesses - make.fun bounty entry.

Writes a single line (at most 200 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt:
a home Wi-Fi router's excuse for dropping the connection at the exact moment
a movie reaches its climax.

Deterministic: the same bytes on every run. Standard library only, no network,
no randomness, no input read.
"""

import os
import sys

ENTRY = "You only notice me when I stop working, so I stopped working at the best part."

DEFAULT_OUTPUT = "/output/entry.txt"


def write_entry(path, text):
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def resolve_output_path(args):
    """Pick the output path: argv[1], then $OUTPUT_PATH, then $MAKEFUN_OUTPUT_DIR, then the default."""
    if args:
        return args[0]
    env_path = os.environ.get("OUTPUT_PATH")
    if env_path:
        return env_path
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    return DEFAULT_OUTPUT


def main() -> None:
    path = resolve_output_path(sys.argv[1:])
    write_entry(path, ENTRY)


if __name__ == "__main__":
    main()
