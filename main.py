#!/usr/bin/env python3
"""The Mosquito That Found You at 3 A.M.: One Line — make.fun entry.

Pure stdlib, no network. Writes the mosquito's single line to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt), mode 0644,
after checking it against the published gate: UTF-8 text of
1 to 100 characters, not only white space. The line names the time
(3:07 a.m.), the place in the room (the bedside phone charger) and
the bite spot (the eyelid), in the mosquito's own smug review voice.
"""
import os
import sys

LINE = (
    "3:07 a.m. on your bedside phone charger: I bit your eyelid. "
    "Five stars: breakfast in bed."
)


def gate(text, label):
    if not text.strip():
        raise SystemExit(f"{label}: only white space")
    if not 1 <= len(text) <= 100:
        raise SystemExit(f"{label}: {len(text)} characters, outside 1-100")
    text.encode("utf-8")


def main():
    gate(LINE, "line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
        fh.flush()
        os.fsync(fh.fileno())
    os.chmod(out_path, 0o644)
    with open(out_path, encoding="utf-8") as fh:
        written = fh.read()
    gate(written.strip(), "written entry")
    if written != LINE + "\n":
        raise SystemExit("written entry differs from the line")
    print(f"wrote {out_path}: {len(LINE)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
