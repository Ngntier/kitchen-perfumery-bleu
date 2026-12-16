#!/usr/bin/env python3
"""Kitchen perfumery: a small-batch Bleu-inspired recipe generator."""

import os
from pathlib import Path


# Weights are grams for a roughly 30 g finished bottle.
# Bright notes sit on top; woods and incense anchor the dry-down.
NOTE_LEDGER = [
    ("lemon", 1.2, "top"),
    ("grapefruit", 1.0, "top"),
    ("mint", 0.3, "top"),
    ("ginger", 0.5, "heart"),
    ("cedarwood", 1.4, "base"),
    ("sandalwood", 1.0, "base"),
    ("incense", 0.6, "base"),
]

CARRIER_GRAMS = 24.0


def ingredient_lines():
    lines = []
    for name, grams, layer in NOTE_LEDGER:
        lines.append(f"- {name}: {grams:.1f} g ({layer})")
    lines.append(f"- perfumer's alcohol: {CARRIER_GRAMS:.1f} g (carrier)")
    return lines


def method_lines():
    # Order matters: dissolve the resinous base first so the citrus
    # lands on an already-woody floor instead of flashing off alone.
    return [
        "",
        "Method: stir incense, cedarwood and sandalwood into the alcohol",
        "until clear, then fold in ginger, mint, grapefruit and lemon.",
        "Cap and shake 30 seconds. Macerate dark and cool for 14 days,",
        "shaking daily the first week, then rest 3 days before bottling.",
        "Bright citrus up top; ginger warms the heart; woods hold the",
        "clean blue-hour dry-down.",
        "",
        "Safety: patch-test a drop on the inner forearm, wait 24 hours,",
        "stop if irritated; keep from eyes and open flame.",
    ]


def assemble_recipe():
    total = CARRIER_GRAMS + sum(g for _, g, _ in NOTE_LEDGER)
    parts = []
    parts.append("Bleu Hour, a kitchen-scale echo (30 g)")
    parts.append("")
    parts.append(f"Weigh into a clean glass vial (about {total:.1f} g total):")
    parts.extend(ingredient_lines())
    parts.extend(method_lines())
    return "\n".join(parts) + "\n"


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(assemble_recipe(), encoding="utf-8")


if __name__ == "__main__":
    main()
