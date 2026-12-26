# Claims: do repeats fall at the change of line, and wrong letters not?

*This is the plan as it was written, with the results added underneath. Names in it: "missing-bars" is now `wrong-letters`, "left-out-letters" is now `repeats`, and "README" means our private working notes. "Open" and "closed" half are the explored and tested half of the paper.*
25 December 2026. Written after exploring the open half, before running the closed half.

## Seen beforehand
- Closed half: letter pairs of the wrong letters (missing-bars), and counts of each kind of slip. **Not seen: where in the line any of them fall.** 106 repeats of two letters or more, 1,958 wrong letters.
- Open half, everything (`result-open.txt`):
```
repeat 2+: 107 slips, 82 find spots, 31 at a line change, plain chance 7.7, fair chance 13.7, ratio to fair 2.26 (1.65 to 3.06)
repeat 1: 307 slips, 176 find spots, 52 at a line change, plain chance 24.6, fair chance 20.6, ratio to fair 2.53 (1.82 to 3.39)
other extra: 490 slips, 236 find spots, 42 at a line change, plain chance 33.1, fair chance 40.2, ratio to fair 1.04 (0.76 to 1.37)
swap: 2414 slips, 571 find spots, 147 at a line change, plain chance 177.6, fair chance 182.6, ratio to fair 0.81 (0.70 to 0.93)
-- inside words only
repeat 2+: 61 slips, 48 find spots, 15 at a line change, plain chance 4.6, fair chance 1.7, ratio to fair 8.71 (5.13 to 12.56)
repeat 1: 256 slips, 147 find spots, 39 at a line change, plain chance 20.4, fair chance 6.4, ratio to fair 6.11 (4.40 to 7.76)
other extra: 349 slips, 175 find spots, 10 at a line change, plain chance 23.3, fair chance 4.8, ratio to fair 2.09 (0.97 to 3.33)
swap: 1850 slips, 469 find spots, 46 at a line change, plain chance 135.0, fair chance 29.5, ratio to fair 1.56 (1.17 to 1.95)
```
- 31 open repeats at a line change were read. They look like real repeats. Some are whole words (*quae / quae*).
- Versions of this measure tried: three. First by the place of the bracketed letters (24.5% start a line, against 7.2%), then by the join between the copies (4.0 times plain chance), then against fair chance (2.26). Each was a stricter version, and the strictest is the test.

**Fair chance.** Lines break between words and syllables, and repeats are words and syllables, so some would meet by accident. Each join is compared with joins of the same kind: new word or not, and vowel or consonant around it. That took away about half the effect.

**Can't look it up:** no count found. **Who would use it:** see README.

## Test
`python3 -I linebreak.py edh_data_text.csv closed`, run once. Ranges from redrawing find spots. Repeats of a single letter are reported, not judged, since doubled letters can be a way of spelling.

## Predictions and pass marks
1. **Repeats of two letters or more gather at line changes.** *Confirmed:* at least 1.5 times fair chance and bottom of the range above 1. *Failed:* below 1.2. Otherwise *can't tell*.
2. **Inside words too.** *Confirmed:* at least 3 times fair chance and bottom of the range above 1.5. *Failed:* below 1.5. Otherwise *can't tell*.
3. **Wrong letters don't.** *Confirmed:* top of the range below 1.25. *Failed:* bottom above 1.25. Otherwise *can't tell*.

Chance of the first part of 1 (1.5 times or more): 99% if the effect is as seen, 48% if it is 1.5, 3% if there is none.

**Awkward already:** inside words, wrong letters in the open half did gather somewhat at line changes (1.56, 1.17 to 1.95). Prediction 3 is about all of them together. The inside-word figure will be reported beside it either way.

## What it would not show
- **Who slipped:** the person laying out the text or the one cutting it.
- That the draft was laid out in the same lines as the stone, or not.

## Dull explanations to try next
Editors choosing to call something a repeat more readily at a line change; abbreviations that differ in the two copies (missed here); formulas that stand at line starts; a few corpora or provinces; long repeats of whole lines.

Checksums (first 16): linebreak.py d1e3371757b0ac74, load.py 31a48fa56cc36736

---
## Result, 25 December 2026, closed half run once (`result-closed.txt`)
1. **Confirmed.** 3.11 times fair chance (2.35 to 4.01).
2. **Confirmed.** Inside words 10.43 (5.85 to 15.59). Probably too high: see the awkward part in the README.
3. **Confirmed.** Wrong letters 0.96, top of the range 1.09. But inside words 1.88 (1.36 to 2.41), as in the open half.
One check after the test, on both halves: `after_test.py`.
