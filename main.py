"""Your Fridge Writes Your Dating Profile - one line, in the fridge's voice."""

import os

LINE = (
    "I'm his fridge. I've seen him at 2:47 a.m. in his underwear, "
    "eating shredded cheese by the fistful and whispering 'protein.' "
    "Swipe right. I need a night off."
)


def write_line():
    text = " ".join(LINE.split())
    assert 1 <= len(text) <= 200, len(text)
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(os.path.join(env_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join(".", "output", "entry.txt"))
    for path in targets:
        try:
            folder = os.path.dirname(path)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text + "\n")
        except Exception:
            pass


if __name__ == "__main__":
    write_line()
