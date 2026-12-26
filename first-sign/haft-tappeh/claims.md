# Claims: the Hilprecht result, at a second site
25 December 2026. Written before any sign width from this set was looked at.

## Seen beforehand
- This set: column names, three sample rows with their boxes, and counts. 243 lines on 45 tablets fit the rules.
- Hilprecht: everything. First sign -0.11 in one half and -0.13 in the other; last but one minus first -0.09 and -0.21.

**Can't look it up; who would use it:** as in Hilprecht.

## Test
`python3 -I planning.py ht.csv closed`, run once. Same file, rules and measure as Hilprecht (checksum below).

## Predictions and pass marks (the same as Hilprecht)
1. **The first sign is already squeezed.** *Confirmed:* slope -0.04 or lower and top of the range below 0. *Failed:* slope above -0.02. Otherwise *can't tell*.
2. **The last but one is squeezed more than the first.** *Confirmed:* the whole range of the difference below 0. *Failed:* difference above 0. Otherwise *can't tell*.

This set is about 0.4 times the size of the Hilprecht closed half. Chance of passing 1 is roughly 64% if the effect is the same size, so *can't tell* would not be a surprise.

## Differences that could matter
Another box-drawer; most pieces are fragments; Akkadian spelled out in syllables, so fewer kinds of sign.

Checksums (first 16): planning.py 95dc73314a96515a, load.py 564e80e5579f6251

---
## Result, 25 December 2026, run once (`result-closed.txt`)
1. **Confirmed.** First sign -0.107 (-0.187 to -0.028).
2. **Can't tell.** Last but one minus first -0.065 (-0.149 to +0.024).
