from pathlib import Path

LINE = 'Your session expired 3 seconds before you hit Submit, so please log in again and retype everything — for your security, we remembered nothing except how to waste your time.'

def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)

if __name__ == "__main__":
    main()
