"""The 2 AM Fridge Excuse: one line, under 15 words, from the fridge."""

import os
from pathlib import Path

# Second pass: a clock time, the bathrobe, and the cake as accomplice.
# Fourteen words, inside the fifteen word limit.
LINE = "Curfew was 10. The leftovers left in your bathrobe, and the cake went willingly."


def write_entry() -> None:
    """Write the line where the judge reads it, guarding each path."""
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(Path(env_dir) / "entry.txt")
    targets.append(Path("/output/entry.txt"))
    targets.append(Path("output/entry.txt"))
    for target in targets:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(LINE + "\n", encoding="utf-8")
        except OSError:
            continue


if __name__ == "__main__":
    write_entry()
    print(LINE)
