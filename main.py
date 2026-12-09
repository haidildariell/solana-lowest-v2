"""Solana lowest-price prediction entry.

Writes one line to /output/entry.txt: a single predicted lowest SOL price
in USD for the next 24 hours, plus a short reason pointing at a concrete
level. Deterministic, standard library only, no network access.
"""

import os

ENTRY = "$56.42: SOL retests the Dec 6 $56.49 low and sweeps the stops sitting just beneath it."

# Competition gate: entry.txt must be UTF-8 text of 1 to 180 characters.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 180


def build_entry():
    """Return the entry line, enforcing the competition gate first."""
    text = ENTRY.strip()
    if not GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS:
        raise ValueError(
            "entry length %d outside gate %d-%d"
            % (len(text), GATE_MIN_CHARS, GATE_MAX_CHARS)
        )
    if "\n" in text:
        raise ValueError("entry must be a single line")
    return text


def main():
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(build_entry())


if __name__ == "__main__":
    main()
