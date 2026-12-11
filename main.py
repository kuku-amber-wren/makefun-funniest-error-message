"""Entry for Funniest Error Message for Real Life Wins.

One funny single-sentence error message for an everyday human
problem, realistic error code included: the fridge light works,
the leftovers have other plans. The program validates a 25-word,
180-character gate and writes the message to /output/entry.txt.
"""

import os


MAX_CHARS = 180
MAX_WORDS = 25

ENTRY = (
    "ERROR 0x00000409: The fridge light works fine, but the "
    "leftovers have filed for emancipation and refuse to be eaten."
)


def build_entry() -> str:
    """Return the error message.

    Revised draft: "the fridge light works fine" sets up the
    deadpan contrast better than "is on", so the emancipation
    punchline lands harder.
    """
    return ENTRY


def check_entry(entry: str) -> None:
    """Enforce the gate: one sentence, at most 25 words and 180 chars."""
    assert "\n" not in entry, "entry must be one sentence"
    assert 0 < len(entry) <= MAX_CHARS, f"entry is {len(entry)} characters"
    assert len(entry.split()) <= MAX_WORDS, f"entry is {len(entry.split())} words"
    assert entry.startswith("ERROR"), "entry must carry an error code"


def main() -> None:
    entry = build_entry().strip()
    check_entry(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"OK: {len(entry)} chars, {len(entry.split())} words: {entry}")


if __name__ == "__main__":
    main()
