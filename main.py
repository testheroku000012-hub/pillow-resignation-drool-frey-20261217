"""Midnight text from a pillow, blind-ranking winner.

Two rival angles lost: being flipped four times, and guarding the
secret of where drool goes. The resignation letter won because the
11:47 timestamp makes the broken 'five more minutes' promise feel
documented, and signing in drool is a signature only a pillow has.
"""

# Judged line, 95 of 140 characters, ending in a period as the
# brief requires. The clock time is load-bearing; do not round it.
ENTRY = "You said 'five more minutes' at 11:47, so consider this my resignation letter, signed in drool."


def emit() -> None:
    """Deliver the pillow's message to the sealed output file."""
    from pathlib import Path

    note = Path("/output/entry.txt")
    note.parent.mkdir(parents=True, exist_ok=True)
    note.write_text(ENTRY, encoding="utf-8")


# Second pass: wording locked by the peer gate; this revision
# only documents why the timestamp must stay exact.
if __name__ == "__main__":
    emit()
