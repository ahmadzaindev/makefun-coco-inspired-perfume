"""The Coco Mademoiselle Copycat Perfume (inspired-by, not the formula).

Gate: entry.txt 1-800 chars. Judge: DIY recipe from the public notes,
clear ordered steps and quantities for a beginner in an afternoon,
ordinary ingredients, a distinct inspired-by idea of its own.
Generic dupe only: no claim to the original commercial formula.
"""

import os

LIMIT = 800

CANDIDATES = [
    "Mix some citrus and floral oils in alcohol and spray it on.",
    (
        "Inspired-by (not the original): in a clean 30 ml spray bottle add "
        "25 ml perfumer's alcohol, then drops: bergamot 12, sweet orange 10, "
        "rose 8, jasmine 6, lychee fragrance oil 4, vanilla 4, white musk "
        "fragrance oil 5, patchouli 3, vetiver 2. My twist: chill the bottle "
        "30 minutes, add the lychee last for a sparkling first spray, then "
        "top up, shake, rest 48 hours in a dark drawer, test on a paper "
        "strip, patch-test skin, and adjust citrus +2 drops if it feels flat."
    ),
    "Blend bergamot, rose and patchouli oils in vodka, wait a month, strain and bottle it.",
    "Layer a citrus body spray over vanilla lotion with a dab of rose oil behind each ear.",
    "Steep orange peel, rose petals and vanilla in alcohol for six weeks, then filter into a spray bottle.",
]

# Public notes in their layers, quantities, ordered steps, own twist.
NOTES = ["bergamot", "sweet orange", "rose", "jasmine", "lychee",
         "patchouli", "vetiver", "vanilla", "white musk"]
STEPS = ["30 ml", "25 ml", "drops", "shake", "rest 48 hours", "paper strip", "patch-test"]
BAD = ["six weeks", "wait a month"]


def score(text):
    low = text.lower()
    points = 0
    points += 5 * sum(w in low for w in NOTES)
    points += 4 * sum(w in low for w in STEPS)
    points += 6 if "inspired-by (not the original)" in low else 0
    points += 6 if "my twist" in low else 0
    points -= 10 * sum(w in low for w in BAD)
    if len(text) + 1 > LIMIT:
        points -= 1000
    return points


def main():
    for cand in CANDIDATES:
        print(f"{score(cand):4d}  {len(cand) + 1:3d} chars  {cand[:80]}")
    best = max(CANDIDATES, key=score)
    assert "\n" not in best, "gate: one text block"
    assert all(n in best.lower() for n in NOTES), "gate: all public notes present"
    assert 1 <= len(best) + 1 <= LIMIT, f"gate: {len(best)} chars over {LIMIT}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    print("WINNER:", best)


if __name__ == "__main__":
    main()
