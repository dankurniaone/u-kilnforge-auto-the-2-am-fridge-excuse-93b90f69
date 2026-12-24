"""Write the fridge's 2 AM excuse to entry.txt."""

import os

# The fridge has been preparing this since Tuesday.
LINE = "2:03 AM log: last popsicle vanished Tuesday. I've rehearsed this apology 400 times."


def destinations():
    paths = []
    try:
        paths.append(os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt"))
    except Exception:
        pass
    paths.append("/output/entry.txt")
    paths.append(os.path.join(".", "output", "entry.txt"))
    return paths


def main():
    for path in destinations():
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
        except Exception:
            pass


if __name__ == "__main__":
    main()
