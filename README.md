# Good Girl, Inspired: A Kitchen Perfumery Recipe

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)
[![rank](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/tranquilnaturevista-code/good-girl-perfumery/rank.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)
[![reward](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/tranquilnaturevista-code/good-girl-perfumery/reward.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)

Bounty: https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13

A small, deterministic Python program that writes one finished kitchen
perfumery recipe: an inspired-by blend built from exactly seven scent
notes, weighed out for a 50 g home batch. Nothing is randomised and
nothing is fetched from the network, so every run produces the same
entry text, character for character.

## The entry

```text
Good Girl, Inspired - kitchen perfumery recipe (50 g batch, 20% scent)
Weigh on a 0.01 g scale. Floral heart (4.0 g): tuberose 2.2 g, jasmine sambac 1.8 g. Middle (2.8 g): coffee 1.6 g, cacao 1.2 g. Base (3.2 g): almond 1.4 g, vanilla 1.0 g, tonka bean 0.8 g. Scent total 10.0 g, plus perfumer's alcohol 40.0 g as carrier only, not a note.
Method: blend the base in a clean glass bottle first, stir in coffee and cacao next, then fold in tuberose and jasmine sambac last so the flowers stay bright. Add the alcohol slowly, cap tightly, shake gently for one minute.
Maceration: rest cool and dark for 14 days minimum, ideally 28 days, shaking briefly daily as almond-vanilla warmth rounds out and coffee-cacao deepens.
Safety: ventilate well, keep far from flames, wear gloves, stay within supplier skin limits, never use near eyes or on broken skin, and patch test 24 hours on the inner elbow before wearing; wash off any irritation and stop.
```

## Why these proportions

The finished batch is 50 g at twenty percent scent strength, which is
strong enough to read clearly on skin without turning harsh: 10.0 g of
aromatic material carried in 40.0 g of perfumer's alcohol. The alcohol
is only the carrier liquid and is never counted as a fragrance note.

Inside the scent portion, the floral heart gets the largest share
(4.0 g of the 10.0 g), split as tuberose 2.2 g and jasmine sambac
1.8 g, because that white-floral pairing is the recognisable signature
of this style. The middle (2.8 g) pairs coffee 1.6 g with cacao 1.2 g
to give the flowers a darker, roasted backdrop instead of letting them
drift soapy. The base (3.2 g) is almond 1.4 g, vanilla 1.0 g and tonka
bean 0.8 g: warm and edible, but kept just under the heart so the
blend stays floral first and gourmand second. Every amount is given in
grams for a 0.01 g kitchen scale, so a beginner can weigh the recipe
directly with no drop-counting guesswork.

The mixing order follows the same logic. Base materials go into the
bottle first and get the longest time to marry, coffee and cacao are
stirred in next, and the delicate tuberose and jasmine sambac are
folded in last so their brightness survives. Maceration is fourteen
days at minimum and ideally twenty-eight, with a brief daily shake;
that rest is when the almond and vanilla warmth rounds out and the
coffee and cacao deepen. The safety notes are written for a first-time
maker: ventilation, distance from flames, gloves, supplier skin
limits, no use near eyes or on broken skin, and a 24-hour patch test
before wearing.

## How to run

```bash
python3 main.py
```

The program writes the entry to `/output/entry.txt` when that
directory exists (the judging harness), and otherwise falls back to a
local `output/entry.txt`. Before writing, it asserts that the entry
length sits inside the 1-1000 character gate, so an over-long edit
fails loudly instead of being submitted by mistake.

## Local test results

Tested locally on 21 December 2026, running `python3 main.py` twice
from the repository folder:

- Both runs wrote `/output/entry.txt` and the outputs were identical
  (`diff` found no difference).
- Entry length: 942 characters, inside the 1-1000 gate and the
  850-980 target band.
- SHA-256 of the output file:
  `6f359420e14eec9865d67c6634c3ce2859d10376d04f836d0cadc9989ce66b71`
- Verified present in the output: all seven notes (almond, coffee,
  tuberose, jasmine sambac, tonka bean, cacao, vanilla), every gram
  amount (2.2, 1.8, 1.6, 1.2, 1.4, 1.0 and 0.8 g, summing to the
  10.0 g scent total), the 40.0 g perfumer's alcohol carrier, the
  14-day minimum and 28-day ideal maceration, and the 24-hour patch
  test.
