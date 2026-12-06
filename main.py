"""Hot Take entry for make.fun: one unhedged sentence, written with no newline."""

import os
import sys


TAKE = "The agent fixes the bug you described, not the bug you have."


def _output_candidates():
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        if os.path.isdir(entry_out):
            yield os.path.join(entry_out, "entry.txt")
        else:
            yield entry_out
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        yield os.path.join(out_dir, "entry.txt")
    yield "/output/entry.txt"
    yield os.path.join(os.getcwd(), "entry.txt")


def _write_line(path, text):
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main():
    for target in _output_candidates():
        try:
            _write_line(target, TAKE)
            return 0
        except OSError:
            continue
    return 1


if __name__ == "__main__":
    sys.exit(main())
