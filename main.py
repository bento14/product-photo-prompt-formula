#!/usr/bin/env python3
"""The Product Photo Prompt Formula (make.fun entry).

Writes one reusable fill-in prompt formula plus one filled example to
entry.txt, under 120 words and inside the 1-780 character gate.

Design: every photographic decision is a labeled slot, but each slot
carries a locked studio default, so a seller swaps only the PRODUCT
slot and pastes. That keeps the formula specific (nothing left to
guessing) and reusable (one swap, nothing else rewritten).
"""

import os
import sys

MAX_CHARS = 780
MAX_WORDS = 119

FORMULA = (
    "FORMULA: Studio e-commerce photo of [PRODUCT: color + material + size], "
    "centered, fills 80% of square frame; [ANGLE: three-quarter, eye-level]; "
    "[LENS: 85mm, f/8, sharp front to back]; "
    "[LIGHTING: large softbox 45° upper-left, white bounce right, one soft shadow]; "
    "[BACKGROUND: seamless matte white, product grounded by its shadow]; "
    "[STYLE: clean commercial, true color, undistorted shape/logo, crisp label, "
    "no hands, props, reflections or extra text]. Swap only PRODUCT."
)

EXAMPLE = (
    "EXAMPLE: Studio e-commerce photo of a matte sage ceramic mug, 350ml, handle visible, "
    "centered, fills 80% of square frame, three-quarter eye-level, 85mm f/8, softbox 45° "
    "upper-left, bounce right, seamless matte white, clean commercial, true sage glaze, "
    "undistorted rim, soft shadow."
)


def build_entry():
    return FORMULA + " " + EXAMPLE


def resolve_output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def gate_failures(text):
    failures = []
    if not text or not text.strip():
        failures.append("entry must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        failures.append("entry is %d chars, over %d" % (len(text), MAX_CHARS))
    if len(text.split()) > MAX_WORDS:
        failures.append("entry is %d words, over %d" % (len(text.split()), MAX_WORDS))
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("entry must be valid UTF-8")
    return failures


def main():
    entry = build_entry()
    failures = gate_failures(entry)
    if failures:
        sys.exit("; ".join(failures))
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
