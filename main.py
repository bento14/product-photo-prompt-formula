#!/usr/bin/env python3
"""The Product Photo Prompt Formula (make.fun entry, v2).

Writes one reusable fill-in prompt template plus one filled example to
entry.txt, under 120 words and inside the 1-780 character gate.

Design (v2): slots follow the judge's order -- lighting, background,
angle, lens, style -- and each carries a locked studio default, so a
seller swaps only the PRODUCT slot and pastes. The example resolves
every slot in the same order on one specific small product, so the
template-to-example mapping is visible at a glance. Contact shadow,
no horizon line, label to camera, photorealistic true color and
proportions lock the decisions sellers usually get wrong.
"""

import os
import sys

MAX_CHARS = 780
MAX_WORDS = 119

TEMPLATE = (
    "TEMPLATE (swap only PRODUCT): Studio e-commerce photo, "
    "[PRODUCT: color/material/size/detail], centered, 80% of square frame; "
    "[LIGHTING: diffused softbox 45° upper-left, white fill right, "
    "soft contact shadow]; "
    "[BACKGROUND: seamless matte-white sweep, no horizon]; "
    "[ANGLE: 30° three-quarter, level with center, label to camera]; "
    "[LENS: 85mm f/8, sharp front-to-back]; "
    "[STYLE: photorealistic, true color/proportions, crisp logo/text, "
    "no hands/props/watermark/extras]."
)

EXAMPLE = (
    "EXAMPLE: Studio photo, matte sage ceramic mug, 350ml, handle right, "
    "centered, 80% of square frame; softbox 45° upper-left, fill right, "
    "contact shadow; matte-white sweep; 30° three-quarter, "
    "level with center; 85mm f/8, tack-sharp; photorealistic, "
    "true sage glaze, undistorted rim, no hands/props/watermark."
)


def build_entry():
    return TEMPLATE + " " + EXAMPLE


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
