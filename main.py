"""Kitchen-table bouquet: an inspired-by J'adore recipe in 40 drops.

Writes the entry text to /output/entry.txt (or to a directory given as
the first argument, for local clean-dir testing). Standard library only.
"""

import sys
from pathlib import Path

ENTRY = """The Kitchen-Table Bouquet in 40 Drops
An original inspired-by J'adore blend for one 10 ml spray: fragrance oils for each note below, 8 ml perfumer's alcohol, a funnel and a clean bottle.
Top: pear 3 drops, melon 2, magnolia 2, peach 1, mandarin 2, bergamot 2.
Heart: jasmine 4 drops, lily-of-the-valley 3, tuberose 3, freesia 2, rose 2, orchid 1, plum 2, violet 1.
Base: musk 4 drops, vanilla 2, cedar 2, blackberry 2.
Mix: Add the base drops first, then the heart drops, swirling gently after each layer. Add the top drops last, pour in the alcohol, cap and shake for 20 seconds.
Macerate 10-14 days in a dark cupboard, shaking once daily; bright pear softens into jasmine, settling to clean musk and vanilla, with cedar keeping it from turning syrupy.
Patch-test one spray inside your elbow and wait 24 hours; do not use it if skin itches, reddens or stings.
"""

NOTES = (
    "pear", "melon", "magnolia", "peach", "mandarin", "bergamot",
    "jasmine", "lily-of-the-valley", "tuberose", "freesia", "rose",
    "orchid", "plum", "violet",
    "musk", "vanilla", "cedar", "blackberry",
)


def check(text):
    """Hold the recipe to the gate and to the brief before writing it."""
    if not 1 <= len(text) <= 900:
        raise ValueError(f"entry is {len(text)} characters, gate is 1-900")
    if not text.strip():
        raise ValueError("entry is only white space")
    lowered = text.lower()
    missing = [note for note in NOTES if note not in lowered]
    if missing:
        raise ValueError(f"notes missing from recipe: {', '.join(missing)}")
    for required in ("top:", "heart:", "base:", "mix:", "macerate", "patch-test"):
        if required not in lowered:
            raise ValueError(f"recipe section missing: {required}")
    return len(text)


def main():
    count = check(ENTRY)
    out_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    destination = out_dir / "entry.txt"
    scratch = out_dir / ".entry.txt.scratch"
    try:
        scratch.write_text(ENTRY, encoding="utf-8")
        scratch.replace(destination)
    except BaseException:
        scratch.unlink(missing_ok=True)
        raise
    landed = destination.read_text(encoding="utf-8")
    if landed != ENTRY:
        raise ValueError("landed entry differs from the recipe")
    print(f"wrote {destination}: {count} characters, all 18 notes present")


if __name__ == "__main__":
    main()
