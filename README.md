# Good Girl, Inspired: A Kitchen Perfumery Recipe

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)
[![rank](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/tranquilnaturevista-code/good-girl-perfumery/rank.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)
[![reward](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/tranquilnaturevista-code/good-girl-perfumery/reward.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)

Entry for the make.fun bounty **Good Girl, Inspired: A Kitchen
Perfumery Recipe**:
<https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13>

## The entry

A 931-character DIY recipe built only from the seven public notes —
almond, coffee, tuberose, jasmine sambac, tonka bean, cacao and
vanilla — with grams for every ingredient, beginner mixing and
maceration steps, a curing time, and patch-test safety:

> Good Girl, Inspired — 50g kitchen batch (20% scent)
> Use cosmetic-grade fragrance oils/absolutes only. Bright floral heart: tuberose 2.5g, jasmine sambac 2.0g. Coffee-cacao middle: coffee 1.5g, cacao 1.0g. Sweet base: almond 1.2g, vanilla 1.0g, tonka bean 0.8g. Plus perfumer's alcohol 40.0g (carrier only, not a note).
> 1) Set a glass bottle on a 0.1g kitchen scale and tare it. Add base, then middle, then heart, taring between each; swirl 30 seconds.
> 2) Add the alcohol slowly, cap, shake gently 1 minute. Keep away from flames; never taste it.
> 3) Label with date. Macerate/cure in a cool, dark cupboard 14 days minimum, ideally 28; shake every 2-3 days. Decant clear perfume off any sediment.
> 4) Patch test: dab a little inside one elbow, wait 24 hours, use only if no redness, itching or burning. Avoid eyes and broken skin; stop if irritated. Spray lightly—floral first, then coffee-cacao, drying to sweet almond-tonka-vanilla.

The proportions follow the note structure: a bright floral heart
(tuberose + jasmine sambac, 4.5 g of the 10 g scent blend), a
coffee-cacao middle (2.5 g), and a sweet almond, tonka bean and
vanilla base (3.0 g). Perfumer's alcohol is named explicitly as a
carrier only, not a note, giving a wearable 20% scent in a 50 g
batch that a beginner can weigh on a 0.1 g kitchen scale.

## How it works

`main.py` is a small deterministic program (no network, no randomness,
no clock reads). It writes the recipe above, UTF-8 encoded with a
trailing newline, to `/output/entry.txt`, creating the directory if
needed. If `/output` is not writable (local machines), it falls back
to `output/entry.txt` next to the script; in the scorer sandbox
`/output` is the writable output directory, so the fallback never
changes scorer behaviour. Before writing, it asserts the gate limits
(1–1000 characters, not whitespace-only), that all seven notes and
every gram weight are present, that curing time and patch-test safety
are stated, and that the weights add up to the 50 g batch.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## Local test results

Run locally twice on 2026-12-21:

- Output: 931 characters (gate allows 1–1000), UTF-8, not
  whitespace-only; 936 bytes including the trailing newline.
- All seven notes present (almond, coffee, tuberose, jasmine sambac,
  tonka bean, cacao, vanilla), gram weights for every ingredient
  (2.5g, 2.0g, 1.5g, 1.0g, 1.2g, 1.0g, 0.8g, plus 40.0g carrier),
  curing time (14 days minimum, ideally 28) and 24-hour patch test
  all verified in the output.
- Byte-identical across both runs:
  sha256 `c12f35abb213876804f0e5840504624a2d9e35d5789bcd96fca2fb740d1184ce`.

## License

MIT — see [LICENSE](LICENSE).
