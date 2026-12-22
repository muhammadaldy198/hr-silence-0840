"""One late-reply excuse: HR approved Ruth's silence."""

import os

LINE = (
    "Ruth, my calendar turned your text into a 3-day offsite "
    "at 7:05, and HR approved my silence."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert LINE.count(".") == 1
    assert LINE.startswith("Ruth,")
    assert "3-day offsite at 7:05" in LINE and "HR" in LINE
    assert LINE.endswith("approved my silence.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
