"""ETH Tomorrow: Sharpest Price Call Wins.

Writes a single sharp ETH call for the next trading day to
/output/entry.txt. Deterministic, standard library only, no network.
"""

import os

ENTRY_TEXT = (
    "ETH reclaims $1,467 tomorrow after defending the $1,407 low twice "
    "in 24 hours, as shorts covering into the $1,467 breakout lift it to "
    "$1,490. Dead on a daily close below $1,407."
)

MAX_LENGTH = 240


def count_sentences(text):
    """Count non-empty sentences, split on full stops."""
    return len([s for s in text.split(".") if s.strip()])


def validate(text):
    """Check the entry against the gate: 1-240 chars, non-blank."""
    if not text or not text.strip():
        raise ValueError("entry text must not be blank")
    if len(text) > MAX_LENGTH:
        raise ValueError(
            "entry text is %d chars, over the %d limit" % (len(text), MAX_LENGTH)
        )
    if count_sentences(text) > 2:
        raise ValueError(
            "entry must be 1-2 sentences, got %d" % count_sentences(text)
        )
    if not text.endswith("."):
        raise ValueError("entry text must end with a full stop")
    return text


def main():
    text = validate(ENTRY_TEXT)
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print("wrote %d chars to %s" % (len(text), output_path))


if __name__ == "__main__":
    main()
