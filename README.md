# Good Girl, Inspired: A Kitchen Perfumery Recipe

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)
[![rank](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/tranquilnaturevista-code/good-girl-perfumery/rank.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)
[![reward](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/tranquilnaturevista-code/good-girl-perfumery/reward.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)

Entry for the make.fun bounty **Good Girl, Inspired: A Kitchen
Perfumery Recipe**:
<https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13>

## The entry

A 977-character DIY recipe built only from the seven public notes —
almond, coffee, tuberose, jasmine sambac, tonka bean, cacao and
vanilla — with grams for every ingredient, beginner mixing and
maceration steps, a curing time, and patch-test safety:

> Good Girl, Inspired — 50g kitchen batch (20% scent)
> Use skin-safe cosmetic oils/absolutes only; check supplier skin limits. Bright floral heart: tuberose 2.2g, jasmine sambac 1.8g. Coffee-cacao middle: coffee 1.7g, cacao 1.1g. Sweet base: almond 1.3g, vanilla 1.0g, tonka bean 0.9g. Plus perfumer's alcohol 40.0g (carrier only, not a note).
> 1) Work ventilated, away from flames. Tare a clean glass bottle on a 0.1g scale; add base, middle, then heart, taring between each. Swirl 30 seconds.
> 2) Add alcohol slowly, cap, shake gently 1 minute. Never taste it; keep from children/pets.
> 3) Label date + ingredients. Macerate/cure cool/dark 14 days minimum, ideally 28; shake gently every 2-3 days. Rest 48 hours if cloudy, then decant clear perfume off sediment.
> 4) Patch test: dab inside one forearm, wait 24 hours; use only if no redness, itching or burning. Avoid eyes/broken skin; stop if irritated. Spray lightly: bright florals, coffee-cacao, then sweet almond-tonka-vanilla.

The proportions follow the note structure: a bright floral heart
(tuberose + jasmine sambac, 4.0 g of the 10 g scent blend), a
coffee-cacao middle (2.8 g), and a sweet almond, tonka bean and
vanilla base (3.2 g), so the potent florals stay bright without
burying the gourmand coffee-cacao signature. Perfumer's alcohol is
named explicitly as a carrier only, not a note, giving a wearable
20% scent in a 50 g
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

- Output: 977 characters (gate allows 1–1000), UTF-8, not
  whitespace-only; 980 bytes including the trailing newline.
- All seven notes present (almond, coffee, tuberose, jasmine sambac,
  tonka bean, cacao, vanilla), gram weights for every ingredient
  (2.2g, 1.8g, 1.7g, 1.1g, 1.3g, 1.0g, 0.9g, plus 40.0g carrier;
  scent weights sum to 10.0 g, batch total 50.0 g at 20%),
  curing time (14 days minimum, ideally 28) and 24-hour patch test
  all verified in the output.
- Byte-identical across both runs:
  sha256 `a0d908b3cc964ab07ccdf57389e727d3460f7a86a044d37b24c3790f4a5cb948`.

## License

MIT — see [LICENSE](LICENSE).
