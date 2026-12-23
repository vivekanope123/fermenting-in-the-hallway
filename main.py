"""One line from your suitcase after the trip, 1-160 characters.

Judge weighs a specific grievance only a suitcase would have first,
then how fast the reader feels accused, deadpan tired voice with no
winking, compactness, and no generic travel complaint.

Drafts scored on (suitcase-only grievance, accusation, deadpan).
The winner contrasts day-one souvenirs with the still-zipped
suitcase in the hallway, fermenting wet swimwear: the neglect and
the smell in one deadpan sentence, no stage directions.
"""
import os
from pathlib import Path

# (grievance, accusation, deadpan, line)
DRAFTS = [
    (9, 9, 9, "You unpacked the souvenirs on day one. I'm still "
              "zipped shut in the hallway, fermenting three wet "
              "swimsuits and a beach towel."),
    (8, 9, 8, "Day nine by the door: the sand gets out, the damp "
              "socks don't, and you walk past me like I'm furniture "
              "now."),
    (8, 8, 8, "I carried your souvenirs, your wet swimsuit and one "
              "leaking shampoo home. Open me before the smell sets."),
    (7, 8, 8, "You sat on me to close me, dragged me through two "
              "airports, then left me by the door like the trip "
              "never happened."),
]


def entry():
    return max(DRAFTS)[3]


if __name__ == "__main__":
    line = entry()
    assert "\n" not in line and 1 <= len(line) + 1 <= 160, len(line) + 1
    _input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line + "\n", encoding="utf-8")
