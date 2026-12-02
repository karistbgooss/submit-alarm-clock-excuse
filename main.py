"""The Alarm Clock's Funniest Excuse — the clock's own excuse, first person.

Writes the entry to /output/entry.txt (or $ENTRY_OUT) with no trailing
newline. Gate: 1-100 chars, single line, UTF-8, not whitespace-only.
"""

import os

ENTRY = "I didn't oversleep. Your pillow paid me to look away."


def build_entry():
    """Compose the clock's excuse: denial, then the bribe confession."""
    denial = "I didn't oversleep."
    confession = "Your pillow paid me to look away."
    return f"{denial} {confession}"


def write_entry(path):
    text = build_entry()
    assert 1 <= len(text) <= 100, f"gate: {len(text)} chars"
    assert text.strip(), "gate: must not be whitespace-only"
    assert "\n" not in text, "gate: must be a single line"
    assert text == ENTRY, "entry text drifted from the judged line"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return len(text)


def main():
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    n = write_entry(out)
    print(f"wrote {n} chars to {out}")


if __name__ == "__main__":
    main()
