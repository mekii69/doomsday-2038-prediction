"""Doomsday prediction entry for make.fun.

Writes a single original one-line prediction to /output/entry.txt:
the day the world ends, with a short funny reason. The text is fixed,
so every run produces the same output. Standard library only, no
network access, no input files, no randomness.
"""

from pathlib import Path

PREDICTION = (
    "The world ends on 19 January 2038 at 03:14:07 UTC, "
    "when every computer forgets the year at once and, "
    "too embarrassed to ask, switches itself off."
)

OUTPUT_PATH = Path("/output/entry.txt")


def validate_prediction(text: str) -> str:
    """Reject anything the competition gate would reject, before writing."""
    if not 1 <= len(text) <= 200:
        raise ValueError("prediction must be 1 to 200 characters")
    if not text.strip():
        raise ValueError("prediction must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("prediction must be a single line")
    text.encode("utf-8")  # must be valid UTF-8 text
    return text


def main() -> None:
    text = validate_prediction(PREDICTION)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
