# Claims: is the first sign of a crowded line already squeezed?
25 December 2026. Written after exploring the open half, before running the closed half.

## Seen beforehand
- Closed half: counts only. 601 lines on 76 tablets fit the rules. No widths.
- Open half, everything, below. Also: the last sign of a line is about 13% narrower than the same sign mid-line. The curved edge could do that, so it isn't tested.
- Versions tried: two. The second lets a sign have its own usual width at the line start. The first-sign figure went from -0.122 to -0.110.
```
width
587 lines, 70 tablets
  first: -0.110 (-0.162 to -0.065)
  middle: -0.129 (-0.182 to -0.097)
  last but one: -0.195 (-0.258 to -0.135)
  last: -0.448 (-0.555 to -0.370)
  late minus first: -0.085 (-0.171 to -0.005)
height, for comparison
587 lines, 70 tablets
  first: +0.049 (+0.011 to +0.095)
  middle: +0.012 (-0.015 to +0.064)
  last but one: +0.040 (-0.008 to +0.100)
  last: +0.051 (-0.003 to +0.106)
  late minus first: -0.009 (-0.057 to +0.044)
made-up tablets, planted +0.00: first-sign slope averages -0.004, from -0.071 to +0.058
made-up tablets, planted -0.12: first-sign slope averages -0.103, from -0.170 to -0.040
Ur III only
463 lines, 55 tablets
  first: -0.125 (-0.182 to -0.068)
  middle: -0.143 (-0.182 to -0.102)
  last but one: -0.183 (-0.257 to -0.110)
  last: -0.482 (-0.587 to -0.377)
  late minus first: -0.057 (-0.156 to +0.045)
lines not starting with a number
453 lines, 69 tablets
  first: -0.115 (-0.183 to -0.063)
  middle: -0.111 (-0.164 to -0.084)
  last but one: -0.194 (-0.290 to -0.128)
  last: -0.481 (-0.622 to -0.384)
  late minus first: -0.079 (-0.186 to +0.015)
```
**Reading the numbers.** The slope says how much narrower a sign gets as the *other* signs in its line ask for more room. 0: not squeezed. -1: squeezed enough to keep the line's length the same.

**Can't look it up:** not found measured. **Who would use it:** see README.

## Test
`python3 -I planning.py translit.csv closed`, run once. Lines of four or more signs in one row, in columns with four such lines, every sign type used five times or more. Ranges from redrawing tablets.

## Predictions and pass marks
1. **The first sign is already squeezed.** *Confirmed:* slope -0.04 or lower and top of the range below 0. *Failed:* slope above -0.02. Otherwise *can't tell*.
2. **The last but one is squeezed more than the first.** *Confirmed:* the difference is below 0 with the whole range below 0. *Failed:* difference above 0. Otherwise *can't tell*. In the open half this only just passed, so *can't tell* is likely.

Chance of passing 1: about 99% if the effect is as seen, 88% at -0.08, 58% at half, 2% if there is none.

## What it would not show
- That scribes counted signs or worked from a draft. Copying a text, or writing the same formula daily, would look the same.
- Anything about periods other than Ur III, which is most of the data.

## Dull explanations to try next
Crowded lines may start with signs that are narrow for another reason (names, numbers, formulas); boxes drawn tighter in crowded lines; whole parts of a tablet written smaller; lines after a crowded one; one or two tablets carrying the result.

Checksums (first 16): planning.py 95dc73314a96515a, load.py bcfd85e322816dfe

---
## Result, 25 December 2026, closed half run once (`result-closed.txt`)
1. **Confirmed.** First sign -0.133 (-0.196 to -0.066). Needed -0.04 or lower and the range below 0.
2. **Confirmed.** Last but one minus first -0.212 (-0.297 to -0.126). More than twice the open half's figure, so its size is uncertain.
