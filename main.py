#!/usr/bin/env python3
"""Write the Good Girl inspired kitchen perfumery recipe.

Entry for the make.fun bounty "Good Girl, Inspired: A Kitchen
Perfumery Recipe". Deterministic: no network, no randomness, no clock
reads. Writes one UTF-8 recipe text to /output/entry.txt.

The recipe uses only the seven public notes (almond, coffee,
tuberose, jasmine sambac, tonka bean, cacao, vanilla). Perfumer's
alcohol is named explicitly as a carrier only, not a note, so the
blend is a wearable 20% scent in a 50 g batch instead of neat
absolutes on skin.
"""

from pathlib import Path

ENTRY = """Good Girl, Inspired — 50g kitchen batch (20% scent)
Use cosmetic-grade fragrance oils/absolutes only. Bright floral heart: tuberose 2.5g, jasmine sambac 2.0g. Coffee-cacao middle: coffee 1.5g, cacao 1.0g. Sweet base: almond 1.2g, vanilla 1.0g, tonka bean 0.8g. Plus perfumer's alcohol 40.0g (carrier only, not a note).
1) Set a glass bottle on a 0.1g kitchen scale and tare it. Add base, then middle, then heart, taring between each; swirl 30 seconds.
2) Add the alcohol slowly, cap, shake gently 1 minute. Keep away from flames; never taste it.
3) Label with date. Macerate/cure in a cool, dark cupboard 14 days minimum, ideally 28; shake every 2-3 days. Decant clear perfume off any sediment.
4) Patch test: dab a little inside one elbow, wait 24 hours, use only if no redness, itching or burning. Avoid eyes and broken skin; stop if irritated. Spray lightly—floral first, then coffee-cacao, drying to sweet almond-tonka-vanilla."""

NOTES = (
    "almond",
    "coffee",
    "tuberose",
    "jasmine sambac",
    "tonka bean",
    "cacao",
    "vanilla",
)

GRAMS = ("2.5g", "2.0g", "1.5g", "1.0g", "1.2g", "0.8g", "40.0g")


def main() -> None:
    # Gate guard: the sealed scorer accepts 1-1000 UTF-8 characters,
    # not only whitespace. Fail loudly here rather than silently
    # writing an entry the gate would refuse.
    assert 1 <= len(ENTRY) <= 1000
    assert ENTRY.strip()
    assert all(ch.isprintable() or ch == "\n" for ch in ENTRY)
    # Brief guard: all seven public notes, a gram weight for each
    # ingredient, a stated curing time, and patch-test safety.
    lowered = ENTRY.lower()
    for note in NOTES:
        assert note in lowered, note
    for grams in GRAMS:
        assert grams in ENTRY, grams
    assert "cure" in lowered and "14 days" in ENTRY
    assert "patch test" in lowered and "24 hours" in ENTRY
    # Scent weights add up: 2.5+2.0+1.5+1.0+1.2+1.0+0.8 = 10.0 g of
    # scent plus 40.0 g carrier = the stated 50 g batch at 20%.
    assert abs((2.5 + 2.0 + 1.5 + 1.0 + 1.2 + 1.0 + 0.8 + 40.0) - 50.0) < 1e-9
    text = ENTRY + "\n"
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    except OSError:
        # Local fallback for machines where /output is not writable;
        # in the scorer sandbox /output is the writable output dir,
        # so this branch never changes scorer behaviour.
        fallback = Path(__file__).resolve().parent / "output" / "entry.txt"
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
