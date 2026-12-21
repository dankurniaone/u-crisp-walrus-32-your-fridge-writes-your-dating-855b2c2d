"""Write the fridge's dating profile line to entry.txt.

The profile, as the fridge would write it after years of watching
what actually goes on inside:

    Single, 31: he apologized to a yogurt he let expire, then bought
    the same flavor to make it up to the brand, and somehow I'm the
    cold one.
"""

import os

LINE = (
    "Single, 31: he apologized to a yogurt he let expire, then bought "
    "the same flavor to make it up to the brand, and somehow I'm the cold one."
)


def candidate_dirs():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        yield env_dir
    yield "/output"
    yield os.path.join(os.getcwd(), "output")


def check_line(line):
    # The gate wants 1 to 200 characters of real text, one line only.
    if "\n" in line or not line.strip():
        raise SystemExit("profile must be one non-empty line")
    if not 1 <= len(line) <= 200:
        raise SystemExit(f"profile is {len(line)} characters, limit is 200")


def main():
    check_line(LINE)
    written = []
    for folder in candidate_dirs():
        try:
            os.makedirs(folder, exist_ok=True)
            path = os.path.join(folder, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
            written.append(path)
        except OSError:
            continue
    if not written:
        raise SystemExit("could not write entry.txt anywhere")
    print(written[0])


if __name__ == "__main__":
    main()
