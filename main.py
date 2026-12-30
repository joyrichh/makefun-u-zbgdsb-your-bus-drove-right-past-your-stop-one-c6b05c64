#!/usr/bin/env python3
"""Soup Trauma — entry for make.fun's
"Your Bus Drove Right Past Your Stop - One-Sentence Excuse" bounty.

The program writes exactly one sentence to /output/entry.txt: the excuse
in the bus's own voice for driving right past a rider who was waving at
the stop. The grievance is specific and everyday — the last rider from
that stop boarded carrying soup in an open bowl with no lid — and the
punchline lands in the final words, where a one-sentence joke has to
pay off: the bus kept rolling because its upholstery is still in
therapy. Exactly one full stop in the whole line, so no validator can
read it as multi-sentence.

Candidates considered and rejected: a timetable-and-brisk-walk line
(generic running-late), a wing-mirror argument (funny but the turn
trailed off), a cord-pulling passenger panic (busy), and a
landing-a-plane wave (visual, but the bus had no grievance of its
own). The soup line won because the bus itself is the character with
the grudge, the detail is concrete, and the turn arrives at the end.

Usage:
    python3 main.py [output_path]

Without arguments the sentence is written to /output/entry.txt, as the
harness requires. The optional argument exists for local testing.
Standard library only; deterministic: every run writes the same bytes.
The sentence is 170 characters, inside the gate's 1-280 limit, and it
is spoken by the bus itself about the rider it drove past, as the
judge's brief requires.
"""

import sys
from pathlib import Path

SENTENCE = (
    "I saw you waving at your stop, but the last rider who boarded "
    "there carried soup in an open bowl with no lid, so I kept "
    "rolling because my upholstery is still in therapy."
)
DEFAULT_OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 280  # the gate: one sentence of 1-280 characters


def main(argv: list[str]) -> int:
    output = Path(argv[1]) if len(argv) > 1 else DEFAULT_OUTPUT
    assert 1 <= len(SENTENCE) <= MAX_CHARS, len(SENTENCE)
    assert SENTENCE.endswith(".") and SENTENCE.count(".") == 1  # one sentence
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(SENTENCE + "\n", encoding="utf-8")
    print(SENTENCE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
