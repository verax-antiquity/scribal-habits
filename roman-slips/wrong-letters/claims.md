# Claims: do wrong letters on Roman stones follow cursive look-alikes?

*This is the plan as it was written, with the results added underneath. Names in it: "missing-bars" is now `wrong-letters`, "left-out-letters" is now `repeats`, and "README" means our private working notes. "Open" and "closed" half are the explored and tested half of the paper.*
25 December 2026. Written after exploring the open half and before opening the closed half.

## Seen beforehand
- Closed half: only totals. 39,615 inscriptions, 1,489 single wrong letters, 579 find spots. No letter pairs.
- Open half, everything: all letter pairs and rates. 1,652 slips used. Letters alike in capitals are swapped 13.3 times as often as neutral pairs (95% range 10.5 to 16.9), cursive look-alikes 0.97 times (0.63 to 1.39). Before E/S was added to the list: 0.94 (0.61 to 1.35).
- The cursive pairs differ among themselves: P/T, P/C and B/L came 16 times, 5.2 times neutral; A/R and E/N twice, 0.28 times neutral. The first three were picked out **after** seeing this.
- Without letters echoed from two places either side: 0.95 and 11.4, with the first list. About the same.
- 20 neutral and all 29 cursive slips were read in the open half. They look like real slips.
- Planted test: if 2% of slips were random cursive swaps it was seen 60 times in 60, at 1% 43 in 60.
- Tries so far: one other idea dropped (README), this measure with two versions of the cursive list, one variant.

## Where the lists come from
Cursive: statements by the editors of the Bath and Vindolanda tablets, and E/S from Mallon himself (1978), added after the first open run, when his paper was opened. Capital: published lists, plus pairs sharing strokes, judged by Claude. Pairs that swap in pronunciation are left out, also judged by Claude. All in `lookalikes.py`, fixed before the open half was run through it, but after the open half's commonest swaps had been seen.

**Can't look it up:** no such count found. **Who would use it:** see README.

## Test
`python3 -I lookalikes.py edh_data_text.csv closed`, run once. Measure: slips per chance of a slip (how common both letters are), against neutral pairs. Ranges from redrawing find spots.

## Prediction and pass marks
1. **Capitals, not cursive.** *Confirmed* if the top of the range for cursive pairs is below 2 **and** the bottom of the range for capital pairs is above 5. *Failed* if the bottom for cursive is above 1, or the capital figure is below 5. Otherwise *can't tell*.
2. **P/T, P/C and B/L are an exception** (picked after seeing the open half). *Confirmed* if together they are at least 2 times neutral with the bottom of the range above 1. *Failed* if below 1.5. Otherwise *can't tell*.

If 2 holds, the wording must be: a small trace of cursive, in a few letters.

## What it would not show
- That drafts weren't cursive. A draft may have been misread rarely, or put right by whoever painted the letters on the stone. It would only show that wrong letters aren't evidence for cursive drafts in general.
- Anything about letters **left out**. Mallon's 1978 paper leans on those (*ux* for *uix*, from joined letters in cursive). This test covers only one letter cut for another.
- V/E, a swap Mallon also explained by cursive, is left out here because vowels swap by sound.
- Who made the slip: cutter, painter or modern editor.

## Dull explanations to try next
Editors marking only slips they can explain; one or two corpora with odd habits; Greek letters; slips caused by the next letter; which pairs were called neutral; stems shared in capitals by P/T and B/L.

Checksums (first 16): lookalikes.py 81e5fbc2c2370293, load.py c5f02844066d8403

---
## Result, 25 December 2026, closed half run once (`result-closed.txt`)
1. **Confirmed.** Cursive pairs 1.07 times neutral, top of range 1.47 (needed below 2). Capital pairs 11.8, bottom of range 9.3 (needed above 5).
2. **Confirmed.** P/T, P/C and B/L 3.5 times neutral, bottom of range 1.41 (needed at least 2, bottom above 1). Ten slips: P/T 6, B/L 3, P/C 1.
Level 5, waiting for the break stage. A/R came 7 times against 3.4 expected, and 2 against 3.5 in the open half.

---
## Correction, 25 December 2026, after the fact
The run above used a faulty `load.py` (it misread texts with words given three ways). Rerun with the corrected loader on the half already opened (`result-corrected-closed.txt`): cursive 1.17 (0.83 to 1.52), capital 11.3 (9.1 to 14.3), P/T P/C B/L 3.46 (1.80 to 5.85). Every pass mark is still met. The result as frozen stays above.
