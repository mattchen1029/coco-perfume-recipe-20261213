"""Write a short inspired-by perfume recipe to /output/entry.txt."""

import os

ENTRY = """Coco-Style Citrus Rose, 30 ml (about 60 drops)
You need: a 30 ml spray bottle, small funnel, perfumer's alcohol, and fragrance/essential oils below.
1) Base first (28%): patchouli 5, vetiver 2, vanilla 4, white musk 6 drops.
2) Heart (42%): May rose 12, jasmine 7, lychee 6 drops. Swirl 10 seconds; lychee is the juicy bridge from citrus to rose.
3) Top last (30%), so it stays bright: Sicilian orange 9, bergapten-free bergamot 9 drops.
4) Add perfumer's alcohol to the 30 ml line, cap, shake 20 seconds. Rest dark and cool 48 hours, shaking once daily; wear from day 3 (it softens over a week).
Tune: +2 orange for sparkle, +2 musk for a cleaner dry-down.
Safety: patch-test, avoid eyes/broken skin, keep from flames; use only skin-safe oils at their label limits.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as handle:
    handle.write(ENTRY)
