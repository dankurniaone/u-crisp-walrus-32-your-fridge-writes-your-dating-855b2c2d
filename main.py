"""Write the fridge's dating profile line to entry.txt.

The fridge has watched the same Friday ritual for months. It is done
covering for him.
"""

import os
from pathlib import Path

LINE = (
    "Romantic, well-fed, delusional about portions: Fridays at 7 he "
    "defrosts dinner for two, eats both servings, and whispers "
    "'we're bulking' to me. I am his fridge, not his alibi."
)
LIMIT = 200


def candidate_dirs():
    dirs = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        dirs.append(Path(env_dir))
    dirs.append(Path("/output"))
    dirs.append(Path.cwd() / "output")
    return dirs


def main():
    if not 1 <= len(LINE) <= LIMIT:
        raise ValueError(f"line is {len(LINE)} characters, limit is {LIMIT}")
    written = []
    for directory in candidate_dirs():
        try:
            directory.mkdir(parents=True, exist_ok=True)
            target = directory / "entry.txt"
            target.write_text(LINE + "\n", encoding="utf-8")
            written.append(str(target))
        except OSError:
            continue
    if not written:
        raise OSError("could not write entry.txt to any output directory")
    print(f"wrote {len(LINE)} characters to {', '.join(written)}")


if __name__ == "__main__":
    main()
