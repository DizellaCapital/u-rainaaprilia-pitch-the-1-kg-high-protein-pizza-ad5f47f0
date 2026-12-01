#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza — make.fun bounty entry.

Writes one short pitch (<=600 chars, UTF-8) to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).

Stdlib only, fully deterministic: no randomness, no clock, no network.
The pitch is a direct second-person pitch: what goes into the kilo of
pizza, how the protein adds up to a believable total, and why it is
worth baking tonight in a home oven with supermarket ingredients.
Protein maths behind the ~175 g total: 500 g high-protein bread flour
~60 g, 250 g low-fat Greek yoghurt ~25 g, 200 g chicken breast ~62 g,
150 g mozzarella ~28 g; 60 + 25 + 62 + 28 = 175.
"""

import os

ENTRY = (
    "You can eat a whole kilo of pizza and land about 175 grams of "
    "protein \u2014 if you build it right. Knead 500 g high-protein bread "
    "flour with 250 g low-fat Greek yoghurt into a dough that bakes "
    "crisp outside, soft inside. Top it with tomato sauce, 200 g sliced "
    "chicken breast and 150 g mozzarella melting golden, plus mushrooms "
    "and peppers. The maths: 60 g protein from the flour, 25 g from the "
    "yoghurt, 62 g from the chicken, 28 g from the cheese. Everything "
    "comes from a regular supermarket and bakes in a home oven at 230\u00b0C "
    "in about 20 minutes. Bake it tonight \u2014 pizza that works as hard "
    "as you do."
)


def main() -> None:
    text = ENTRY
    if not (1 <= len(text) <= 600):
        raise SystemExit(f"entry length {len(text)} outside 1-600 chars")
    if not text.strip():
        raise SystemExit("entry is blank")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read back and verify what was written.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise SystemExit("read-back mismatch")
    print(f"wrote {path}: {len(text)} chars")


if __name__ == "__main__":
    main()
