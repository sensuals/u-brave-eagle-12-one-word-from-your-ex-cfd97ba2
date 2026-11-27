"""One Word From Your Ex -- the entry program.

Writes the single word an ex would use to describe the entrant to
/output/entry.txt. Deterministic: no network, no randomness, no clock.
Running it twice produces byte-identical output.

The word is "Raincheck": the ex's word for the one who always said
"let's do it another time" -- and another time never came. It is the
whole relationship in one word: every plan postponed, every promise
deferred, until there was nothing left to schedule.
"""

from pathlib import Path

WORD = "Raincheck"
OUT_DIR = Path("/output")
OUT_FILE = OUT_DIR / "entry.txt"


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    # Exactly the word, no trailing newline: 9 bytes, inside the
    # gate's 1-24 characters, and the smallest text that says it.
    data = WORD.encode("utf-8")
    OUT_FILE.write_bytes(data)
    # Read it back: the entry must be byte-identical to the word.
    # A partial write or a stray newline fails loudly instead of
    # submitting a word the gate would refuse.
    if OUT_FILE.read_bytes() != data:
        raise SystemExit("entry.txt does not match the word")


if __name__ == "__main__":
    main()
