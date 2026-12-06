"""Last Slice, One Line: write a single line in the voice of the last slice."""

import os

LINE = (
    "They rescued the tiny plastic table and shut the lid on me, "
    "the last slice, calling it 'breakfast.' Some rescue plan."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
