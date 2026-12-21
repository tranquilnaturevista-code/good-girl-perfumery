#!/usr/bin/env python3
"""Kitchen perfumery entry: an inspired-by recipe in seven notes only.

The program is deliberately boring and deterministic.  It holds one
finished recipe as plain text, checks the competition length gate, and
writes that exact text to the output file every single run.  No random
choices, no network, no clock, no reading of anything from disk, so two
runs always produce byte-identical results.

Formula thinking, in brief: a 50 g finished batch at twenty percent
scent strength means 10 g of aromatic material carried in 40 g of
perfumer's alcohol.  Inside the scent portion the white-floral heart
leads, because tuberose and jasmine sambac are what make this style of
fragrance recognisable.  Coffee and cacao form a darker middle that
keeps the flowers from turning soapy.  Almond, vanilla and tonka bean
sit underneath as a warm, edible base, and they are blended first so
the heavier materials have the longest time to marry before the more
delicate floral part goes in.
"""

from pathlib import Path


# The complete entry text.  Only seven scent notes appear here:
# almond, coffee, tuberose, jasmine sambac, tonka bean, cacao and
# vanilla.  Perfumer's alcohol is named purely as the carrier liquid,
# never as a fragrance note.
ENTRY = """Good Girl, Inspired - kitchen perfumery recipe (50 g batch, 20% scent)
Weigh on a 0.01 g scale. Floral heart (4.0 g): tuberose 2.2 g, jasmine sambac 1.8 g. Middle (2.8 g): coffee 1.6 g, cacao 1.2 g. Base (3.2 g): almond 1.4 g, vanilla 1.0 g, tonka bean 0.8 g. Scent total 10.0 g, plus perfumer's alcohol 40.0 g as carrier only, not a note.
Method: blend the base in a clean glass bottle first, stir in coffee and cacao next, then fold in tuberose and jasmine sambac last so the flowers stay bright. Add the alcohol slowly, cap tightly, shake gently for one minute.
Maceration: rest cool and dark for 14 days minimum, ideally 28 days, shaking briefly daily as almond-vanilla warmth rounds out and coffee-cacao deepens.
Safety: ventilate well, keep far from flames, wear gloves, stay within supplier skin limits, never use near eyes or on broken skin, and patch test 24 hours on the inner elbow before wearing; wash off any irritation and stop."""


def choose_output_path() -> Path:
    """Prefer the competition output folder, fall back to a local one.

    The judging harness mounts an ``/output`` directory.  On a home
    machine that path usually does not exist and is not writable, so in
    that case we write under ``output/`` next to wherever the program
    was launched from, which keeps local testing simple.
    """
    mounted = Path("/output")
    if mounted.is_dir():
        return mounted / "entry.txt"
    return Path("output") / "entry.txt"


def main() -> None:
    """Validate the entry, write it out, and report where it landed."""
    text = ENTRY.strip()

    # Competition gate: the entry must be between 1 and 1000 characters.
    # Failing loudly here is better than silently submitting something
    # the judges would reject on length alone.
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} outside 1-1000"

    destination = choose_output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text + "\n", encoding="utf-8")

    print(f"wrote {destination} ({len(text)} characters)")


if __name__ == "__main__":
    main()
