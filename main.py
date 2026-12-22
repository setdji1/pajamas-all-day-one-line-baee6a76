"""Write the one-line pajamas excuse entry to /output/entry.txt."""

import os

# One line, well under the 200-character gate: the jeans judge, the
# pajamas never ask questions. That contrast is the whole joke.
ENTRY = (
    "I tried the jeans on and they immediately started judging my "
    "breakfast, so I'm in my pajamas all day — they never ask questions."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
