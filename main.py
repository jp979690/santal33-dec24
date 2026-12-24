#!/usr/bin/env python3
"""Santal 33 at the Kitchen Table: A Beginner's Perfume Recipe

A beginner sandalwood perfume recipe: simple ratios, resting time, safety first.
"""
import os

TEXT = "Beginner kitchen sandalwood (inspired-by, not Santal 33 itself): fill a 10 ml spray bottle with 7 ml perfumer's alcohol, add 25 drops sandalwood oil, 12 drops cedarwood, 6 drops cardamom, 4 drops iris, 3 drops violet leaf and 2 drops leather accord, top with 2.5 ml distilled water. Rest two weeks in a dark cupboard, shaking daily. Spray on skin only after a patch test; never near eyes or open flame."
assert len(TEXT) + 1 <= 1000


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as h:
        h.write(TEXT + "\n")


if __name__ == "__main__":
    main()
