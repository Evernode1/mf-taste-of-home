#!/usr/bin/env python3
"""Entry for make.fun bounty u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4.

Writes one original text to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, else /output). Standard library only,
deterministic: the same bytes on every run.
"""
import os

# One dish, one trick: onions to old-penny colour, then the rice water.

ENTRY = "Mum's chicken curry: fry the onions past golden to the colour of old pennies, then splash in the rice water — that is the taste no recipe writes down."
MAX_CHARS = 200

def main():
    # Validate the cap before writing, so a bad edit fails loudly.
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print("wrote entry.txt (%d chars)" % len(ENTRY))

if __name__ == "__main__":
    main()
