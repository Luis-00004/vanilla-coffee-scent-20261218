"""Radiator Vanilla-Coffee Sachet — a dry room-scent recipe.

Mechanism: instead of simmering, misting, or bottling a liquid, this entry
seals dry kitchen ingredients in a folded coffee filter and lets gentle,
steady warmth — a radiator or sunny windowsill at about 40–45°C, warm to
the palm, never hot — release the aroma slowly. Coarse coffee is the
base; vanilla sugar plus the seeds from a real split vanilla pod — with
the pod itself cut in 4 pieces and sealed inside — keep the vanilla
central rather than buried under the coffee, while cocoa deepens it.
Grated dried orange peel and a small amount of cinnamon (no cloves, so
nothing overpowers the vanilla) add a bright lift and warmth underneath,
so the scent reads rich and calm, never syrupy. A brief dry-pan warming
blooms the spices before sealing, a 12-hour rest in a jar lets the
flavours marry, and on day 7 a 30-seconds-a-side dry-pan re-warm revives
the sachet before it is replaced after 14 days. No simmer pot, no spray
mist, no jar candle — just a dry sachet warmed gently. Room scent only:
never skin or food, and kept away from children, pets, and flames.
"""

import sys
from pathlib import Path

ENTRY = """Radiator Vanilla-Coffee Sachet
Mix 22 g coarse coffee, 9 g vanilla sugar, seeds from 1 split vanilla pod (pod in 4 pieces), 3 g cocoa, 2 g grated dried orange peel, 1 g cinnamon. Warm in a dry pan, low heat, 60 seconds, stirring, until fragrant, not smoking; cool 5 minutes. Spoon with pod pieces onto a coffee filter, fold flat, tie tightly with string. Rest sealed in a jar 12 hours, then lay on a radiator or sunny windowsill at about 40–45°C, warm to the palm, never hot. Squeeze gently daily; day 7, re-warm in a low dry pan 30 seconds a side; replace after 14 days. Room scent only—never skin or food; keep from children, pets, flames. A café at dusk: toasted coffee, vanilla-pod cream, cocoa, bright orange lift, cinnamon underneath—rich, calm, never syrupy."""

REQUIRED = [
    "22 g coarse coffee",
    "9 g vanilla sugar",
    "seeds from 1 split vanilla pod",
    "pod in 4 pieces",
    "3 g cocoa",
    "2 g grated dried orange peel",
    "1 g cinnamon",
    "40–45°C",
    "Room scent only",
]


def self_check(text: str) -> None:
    if not 1 <= len(text) <= 800:
        raise SystemExit(f"FAIL: entry length {len(text)} chars, must be 1-800")
    for element in REQUIRED:
        if element not in text:
            raise SystemExit(f"FAIL: required element missing: {element!r}")


def main() -> None:
    self_check(ENTRY)
    output_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} chars to {output_path}")


if __name__ == "__main__":
    main()
