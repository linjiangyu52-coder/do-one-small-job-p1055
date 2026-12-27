"""Write the shift script to /output/entry.txt.

The entry is one short script, in the order the brief asks for: the
company and what it sells, the small job, the first work, a first score
and what the shift lead asked for, the work again after the fix, and a
last score with the shift lead's last word. It must fit in 1000
characters, trailing newline included.
"""

import os

ENTRY = """Moth & Measure sells made-to-measure curtains.
Job: judge its order form field by field. The fields, with no units and no help text: Width, Drop, Lining, Fitting date.
First work:
Width: keep. Drop: keep. Lining: keep. Fitting date: keep.
Shift lead, 58/100: "You passed every field. A customer who swaps width and drop, or types inches into a centimetre box, still gets curtains for a doorway."
Work again:
Width (cm, across the pole): "Measure the pole, not the window. Centimetres only."
Drop (cm, pole to floor): "Top to bottom - not the width again."
Lining: "Blackout, thermal, or none. Pick one; we cannot sew both."
Fitting date: "Not yet. We offer dates once the cloth has arrived."
Shift lead, 89/100: "Now the form catches the swap before the cloth is cut."
"""

# The parts the brief names, in order. Each must appear, and each after
# the one before it, or the script is not the entry that was asked for.
PARTS = (
    "sells made-to-measure curtains",
    "Job:",
    "First work:",
    "Shift lead, 58/100:",
    "Work again:",
    "Shift lead, 89/100:",
)

MAX_CHARS = 1000


def check(entry: str) -> None:
    """Fail loudly rather than ship a script that breaks the brief."""
    if not entry.strip():
        raise ValueError("entry is empty")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} characters, over {MAX_CHARS}")
    cursor = 0
    for part in PARTS:
        found = entry.find(part, cursor)
        if found < 0:
            raise ValueError(f"missing or out of order: {part!r}")
        cursor = found + len(part)


def main(output_path: str = "/output/entry.txt") -> None:
    check(ENTRY)
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {output_path}")


if __name__ == "__main__":
    main()
