#!/usr/bin/env python3
"""Make the Judge Laugh in One Line — entrypoint.

Writes one original funny line (<=200 chars) to /output/entry.txt.
"""

FRAGMENTS = [
    "My grandfather lived to 94 on bacon, whiskey, and ignoring doctors,",
    "so naturally I eat kale and worry.",
]

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def assemble(parts: list[str]) -> str:
    """Join the fragments into the single entry line."""
    return " ".join(parts)


def validate(line: str) -> None:
    """Enforce the competition gate: 1-200 chars, single line, non-blank."""
    assert line.strip(), "line must not be only whitespace"
    assert "\n" not in line, "line must be a single line"
    assert 1 <= len(line) <= MAX_CHARS, (
        f"line must be 1-{MAX_CHARS} chars, got {len(line)}"
    )


def main() -> None:
    line = assemble(FRAGMENTS)
    validate(line)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
