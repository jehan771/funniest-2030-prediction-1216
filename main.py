"""Write one wholesome, funny prediction for everyday life in 2030."""

from pathlib import Path

LINE = (
    "In 2030, I'll beg my smart fridge for cake at 2 a.m., and it'll "
    "demand the password I forgot I set to protect me from myself."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line must be 1..160 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE
    payload = LINE + "\n"
    try:
        target = Path("/output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(payload, encoding="utf-8")
    except OSError:
        target = Path("output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(payload, encoding="utf-8")


if __name__ == "__main__":
    main()
