"""Entry for the make.fun bounty: Funniest One-Line Excuse for Hitting Snooze."""

import os

LINE = (
    "Five more minutes, please — I'm in the middle of an argument "
    "with a dream goose, and for once I'm winning."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert 20 <= len(LINE) <= 200, "entry length out of range"
    assert LINE.endswith((".", "!", "?")), "entry should end a sentence"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
