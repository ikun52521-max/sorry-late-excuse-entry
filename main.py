"""A late reply, explained by the drafting process itself."""

from pathlib import Path

LINE = (
    "Sorry, I read it at 9:04, composed three replies in my head, "
    "awarded one a prize, and forgot the sending part was also my job."
)
LIMIT = 160


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT
    assert "\n" not in LINE
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
