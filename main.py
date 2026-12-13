#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick — Round-2 polish entry.

Brief: one home recipe line naming a dish and the single trick that
makes it taste like home. The judge weighs how mouth-watering the line
reads first, then humour, then how specific and doable the trick is.
The gate accepts UTF-8 text of 1 to 200 characters in entry.txt.

Round 1 scored mid-field (rank 2220 of 3685): the sensory image worked
but the humour was thin. This round keeps the winning shape — named
dish, one concrete measured trick, sensory payoff — with a fresh dish,
a fresh trick, and a real family-reaction humour beat.

WIN METHOD — three original candidates drafted in-session:

A. "Dad's pork-and-mustard-leaf soup: drop one bruised tamarind pod in
   for the last 90 seconds, no longer — sour enough to wake the rice,
   short enough Dad can't accuse the pot of showing off."
   Rejected: the timed tamarind trick is specific and the joke lands,
   but mustard-leaf soup reads bitter before it reads mouth-watering,
   and the payoff is about the rice, not the dish itself.

B. "Grandma's tomato ngapi chat: pound dried shrimp to dust, fry 40
   seconds in 2 tablespoons peanut oil till the sea argues with a
   bonfire, kill the heat — Uncle quits 'just tasting', fetches a
   plate."
   Rejected: the strongest smell image of the three, but at 196
   characters it is the tightest squeeze, "ngapi chat" needs local
   knowledge to picture, and the uncle beat is a familiar one.

C. "Mum's Shan noodles: slick the empty bowl with 1 teaspoon garlic
   oil and a pinch of sugar before the noodles land — glossy,
   peppery-sweet strands my brother licks clean, then blames the cat."
   CHOSEN: the trick is surprising and doable (season the empty bowl,
   not the noodles) with an exact measure, the payoff is glossy and
   peppery-sweet on the tongue, and the brother blaming the cat is a
   fresh humour beat that also proves the bowl was licked clean.
"""

import hashlib
import os
import sys

LINE = (
    "Mum's Shan noodles: slick the empty bowl with 1 teaspoon garlic "
    "oil and a pinch of sugar before the noodles land — glossy, "
    "peppery-sweet strands my brother licks clean, then blames the cat."
)


def check(line):
    """Refuse to ship anything that breaks the brief's shape."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    if not line.endswith("."):
        raise ValueError("entry must end with a full stop")
    # Pinned shape of the chosen line: 189 chars, 33 words, and the
    # written file (line plus newline) is 192 bytes with this digest,
    # so any accidental edit fails loudly instead of shipping quietly.
    if len(line) != 189 or len(line.split()) != 33:
        raise ValueError("pinned length changed")
    digest = hashlib.sha256((line + "\n").encode("utf-8")).hexdigest()
    if digest != "eca19ca605fdfd3183465d87f2ad00715d49e0b2e5320fcdc3b0acb93c441822":
        raise ValueError("pinned digest changed")
    beats = ("Shan noodles", "empty bowl", "1 teaspoon garlic oil",
             "pinch of sugar", "glossy", "peppery-sweet",
             "licks clean", "blames the cat")
    for beat in beats:
        if beat not in line:
            raise ValueError("missing beat: " + beat)
    order = [line.index(beat) for beat in beats]
    if order != sorted(order):
        raise ValueError("beats out of order")
    lowered = line.lower()
    for generic in ("secret ingredient", "made with love", "just like mom",
                    "tastes like childhood", "comfort food",
                    "chicken curry", "old-teak", "rice-washing",
                    "near-burnt"):
        if generic in lowered:
            raise ValueError("generic or round-1 phrase crept in: " + generic)


def main():
    check(LINE)
    payload = (LINE + "\n").encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(payload)
    with open(path, "rb") as fh:
        if fh.read() != payload:
            raise IOError("entry.txt read-back mismatch")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
