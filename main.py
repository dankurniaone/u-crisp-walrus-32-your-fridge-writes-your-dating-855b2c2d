#!/usr/bin/env python3
"""Fridge Dating r3 entrypoint.

Writes the one-liner to entry.txt in $MAKEFUN_OUTPUT_DIR, /output,
and ./output, each guarded so one unwritable path cannot fail the run.
"""
import os

LINE = "Swipe right to co-parent Gerald, his sourdough starter — he feeds Gerald at 7 a.m. and 7 p.m., skips his own dinner, and I, his fridge, am filing for custody of them both."


def write_entry():
    if not 0 < len(LINE) <= 200:
        raise ValueError(f"entry line length {len(LINE)} outside 1..200")
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.extend(["/output", "./output"])
    seen = set()
    for target in targets:
        if target in seen:
            continue
        seen.add(target)
        try:
            os.makedirs(target, exist_ok=True)
            with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
        except Exception:
            pass
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    write_entry()
