"""Write the fridge excuse line to the output entry file."""

import os

LINE = "Priya, I gave Sam the last samosa. He says thanks; you kick me shut."


def candidate_paths():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        yield os.path.join(env_dir, "entry.txt")
    yield "/output/entry.txt"
    yield os.path.join(".", "output", "entry.txt")


def write_entry():
    for path in candidate_paths():
        try:
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
        except OSError:
            continue


if __name__ == "__main__":
    write_entry()
