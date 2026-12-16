#!/usr/bin/env python3
"""Write one DIY scented-candle recipe to /output/entry.txt."""

import os

ENTRY = """Mahogany Teakwood-inspired candle (original blend, not the proprietary formula)
One 300 ml, ~75 mm-wide jar. Weigh: 200 g soy wax; 16 g fragrance (8% of wax): 6 g rich mahogany, 5 g black teakwood, 3 g dark oak, 2 g frosted lavender; 1 pre-tabbed CD-10 cotton wick, 2 g with tab.
Mahogany/teakwood = warm woody body; oak = dry base; lavender = cool top lift, not soap.
1. Stick wick dead-centre in a warm, clean, dry jar; brace it straight with a pencil across the rim.
2. Melt wax in a jug in simmering water (never direct heat), stirring, to 75°C/167°F (thermometer).
3. Off heat, cool to 60°C/140°F, add fragrance, stir slowly 2 minutes to bind it.
4. Pour slowly at ~55°C/131°F down the jar side, 1 cm headspace (216 g fill); recentre wick.
5. Rest undisturbed 24 h, lid on, cure 14 days before first burn for full scent throw.
Safety: trim wick to 5 mm before each burn; never leave lit unattended, max 4 h, stop at last 1 cm of wax.
"""


def main() -> None:
    text = ENTRY.strip() + "\n"
    if not text.strip() or len(text) > 1000:
        raise ValueError(f"entry must be 1-1000 characters, got {len(text)}")
    if os.path.isdir("/output"):
        out_dir = "/output"
    else:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {path} ({len(text)} characters)")


if __name__ == "__main__":
    main()
