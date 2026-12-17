"""Space 340: Kitchen Perfumery — original inspired-by Libre recipe.

Writes the <=800-character entry to /output/entry.txt
(falling back to ./entry.txt when /output is not writable).
"""

import os

ENTRY = """Kitchen Perfumery: Inspired-by Libre (original, not YSL's formula)
Makes one small ~30g (30ml) spray.

Top: lavender oil 0.9g, mandarin oil 0.6g, blackcurrant bud absolute 0.2g, petitgrain oil 0.4g
Heart: orange blossom absolute 0.7g, jasmine absolute 0.5g
Base: musk (galaxolide) 0.8g, vanilla absolute 0.5g, cedar oil 0.3g, ambergris accord (ambroxan substitute) 0.2g
Carrier: perfumer's alcohol (or 190-proof vodka) 24.9g

Method: Weigh oils/absolutes into a glass vial; swirl. Add alcohol, cap, shake 30 seconds. Macerate cool and dark for 14 days, shaking daily; rest 2 days, coffee-filter if cloudy, then bottle.
Safety — patch test first: dab a little inside your elbow, wait 24 hours; do not use if skin turns red or itchy. Keep from eyes and flames."""

REQUIRED_NOTES = [
    "lavender",
    "mandarin",
    "blackcurrant",
    "petitgrain",
    "orange blossom",
    "jasmine",
    "musk",
    "vanilla",
    "cedar",
    "ambergris",
]


def validate(text):
    assert text.strip(), "entry must not be empty"
    assert len(text) <= 800, f"entry too long: {len(text)} > 800 characters"
    lowered = text.lower()
    for note in REQUIRED_NOTES:
        assert note in lowered, f"missing note: {note}"
    assert "patch test" in lowered, "missing patch-test safety note"
    assert "macerate" in lowered, "missing maceration step"
    assert lowered.count("g,") + lowered.count("g\n") >= 10, "grams missing"


def main():
    validate(ENTRY)
    out_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        out_path = "./entry.txt"
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(ENTRY)
    print(f"\n[{len(ENTRY)} characters, written to {out_path}]")


if __name__ == "__main__":
    main()
