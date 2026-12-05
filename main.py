"""One line to your past self before that trade.

Writes a single original one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python standard library only; deterministic, no network, no randomness,
no file reads outside this repo.
"""

import os

LINE = (
    "Past me, that 25x SOL long at 3:12 a.m. isn't conviction, "
    "it's sleep deprivation in a trench coat - close the tab, "
    "your rent money will still be there in the morning."
)


def main():
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry line must be a single line")
    if not 1 <= len(LINE) <= 280:
        raise SystemExit(
            f"entry line must be 1-280 chars, got {len(LINE)}"
        )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
