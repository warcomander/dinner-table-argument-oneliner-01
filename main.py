"""Serve one dinner-table argument line as this entry's program output.

The line argues an unpopular food opinion — the sort of sentence a guest
blurts out mid-meal and the whole table has to answer.
"""

import os
import sys

ARGUMENT = "The best part of the pizza is the crust, and anyone who leaves it on the plate should pay extra for the toppings they actually ate."


def entry_path():
    """Resolve where the line goes: the grader's output dir, or /output."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(directory, exist_ok=True)
    return os.path.join(directory, "entry.txt")


def serve():
    """Write the line to the entry file and say it out loud."""
    path = entry_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ARGUMENT + "\n")
    sys.stdout.write(ARGUMENT + "\n")
    return path


if __name__ == "__main__":
    serve()
