"""What Your Smart Fridge Judges You For at 2 AM.

Three candidates weighed against the lessons file:
1. the cheese is tired of being stared at (generic, no evidence,
   the obvious cluster for this prompt),
2. a calorie count with a warning tone (judge wants comedy,
   not a health lecture; tone mismatch),
3. fourth opening at a precise time, the leftover rice has been
   "just checking" since 1:40, ending on the fridge asking the
   group chat whether to blame you or the cat again.
Picked 3: precise times as evidence, one complaint, and the
last beat is a spoken question, not an explanation. Gate: 180.
"""

import os

LINE = "2:07 AM, fourth opening: the leftover rice has been 'just checking' since 1:40. Shall I tell Mum it was you, or the cat again?"


def sanity(line):
    if not 1 <= len(line) <= 180:
        raise ValueError(f"line is {len(line)} chars, gate is 180")
    if "2:07" not in line or "fourth" not in line:
        raise ValueError("the evidence (time, fourth opening) went missing")
    return line


def emit(line):
    target_dir = "/output" if os.access("/", os.W_OK) else "./output"
    os.makedirs(target_dir, exist_ok=True)
    path = os.path.join(target_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line)
    return path


if __name__ == "__main__":
    text = sanity(LINE)
    saved = emit(text)
    print(text)
    print(f"[{len(text)}/180 chars -> {saved}]")
