"""Write a one-line excuse for being late to /output/entry.txt."""

import os

ENTRY = "Sorry, the clock-in CAPTCHA made me label 14 traffic lights, then flagged me as the robot anyway."
OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 120


def validate(text):
    """Enforce the gate: 1-120 characters, one line, not only whitespace."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be {MIN_CHARS}-{MAX_CHARS} characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def main():
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
