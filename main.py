import os

# "Mademoiselle at Home" — an original inspired-by blend built only from
# Coco Mademoiselle's public notes. The trick: layer it like the original
# wears — bright citrus first, floral heart, warm patchouli-musk base —
# but from small, cheap essential-oil bottles a beginner already owns.
# Drops are counted into one 10 ml roller bottle, base first so the heavy
# notes anchor the blend before the volatile citrus goes in last.
RECIPE = (
    "Mademoiselle at Home (10 ml roller, inspired by Coco Mademoiselle)\n"
    "You need: a 10 ml roller bottle, fractionated coconut oil, and small "
    "fragrance-oil bottles: bergamot, sweet orange, rose, jasmine, lychee, "
    "patchouli, vetiver, vanilla, white musk.\n"
    "1. Base first: 4 drops patchouli, 2 vetiver, 3 vanilla, 4 white musk.\n"
    "2. Heart: 5 drops rose, 4 jasmine, 2 lychee for the fruity sparkle.\n"
    "3. Top last: 6 drops bergamot, 4 sweet orange (Sicilian-orange brightness).\n"
    "4. Fill to the shoulder with coconut oil, cap, roll between palms 30 seconds.\n"
    "5. Rest 48 hours in a dark drawer, shaking once a day; wear on pulse points.\n"
    "Too sharp? Add 2 drops vanilla. Too sweet? One more drop patchouli. "
    "Citrus sparkles, rose-jasmine blooms, patchouli-musk lingers — "
    "the Mademoiselle arc, mixed in five minutes."
)

OUT_DIR = "/output"
os.makedirs(OUT_DIR, exist_ok=True)
with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as out:
    out.write(RECIPE)
