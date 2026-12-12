"""Your session has expired: the one-line version that hurts.

Entry for make.fun's "Your Session Has Expired: The One-Line Version
That Hurts" bounty. Writes the line to /output/entry.txt and prints it.
"""

from pathlib import Path

LINE = (
    "Your session expired 3 seconds before you hit Submit, so please "
    "log in again and retype everything — for your security, we "
    "remembered nothing except how to waste your time."
)
MAX_CHARS = 199


def write_line(text: str) -> Path:
    """Write text to /output/entry.txt, falling back to ./output."""
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt anywhere")


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    write_line(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
