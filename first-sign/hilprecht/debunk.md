# Attacks, chosen before running. 25 December 2026, by a separate Claude session that did none of the work before

Both halves are open, so these run on both together (1,188 lines, 146 tablets) and on the closed half alone. Same measure and program as the frozen test unless stated. **F** is the first-sign slope, **L** is last-but-one minus first.

| | Way it could be wrong | Test | Holds if |
|---|---|---|---|
| C1 | Short lines stretched, not long lines squeezed. Spreading signs in a short line is already known | Slope of the first sign separately for lines above and below their column's median load | F at -0.04 or lower **above** the median, range below 0, both halves |
| C2 | Formulas: a first sign written narrow because of the phrase it opens | Compare first signs only where the first **two** signs are the same (pairs in 3+ lines) | F at -0.04 or lower, range below 0, both halves |
| C3 | Repeated lines counted as separate | One line for each wording on a tablet | F as C2, both halves |
| C4 | Parts of a tablet written smaller | Take off the average squeeze of the lines just above and below | F as C2, both halves |
| C5 | Boxes drawn tighter in crowded lines | Use the distance from the first sign's left edge to the second's instead of the box width | F as C2, both halves |
| C6 | Luck | Swap loads among lines of one column, 1,000 times | closed half, p below 0.025 for F |
| C7 | A few tablets carry it | Leave out each tablet; drop the three that pull hardest | F stays at -0.04 or lower in every case, both halves |
| C8 | L comes from the right edge: the last but one also sits near the curve | Leave out lines whose last sign starts within 1.5 usual widths of the furthest right point of the column | L below 0 with range below 0, both halves |
| C9 | L comes from formulas or repeats | L under C2-style pairs (last but one with the sign before it) and C3 | L below 0 with range below 0, both halves |

**Verdict rule.** C1 breaking changes the claim to "stretched or squeezed", not "saw a long line coming". C2, C4, C5 or C6 breaking kills the first-sign claim or cuts it to "can't tell". C8 or C9 breaking does the same for L. Others are weak points. The most extreme widths and 20 full rows will be read first.

# Results, 25 December 2026, 04:04 AEST

The frozen result was reproduced exactly from a fresh download. Full output: `debunk-result.txt`. The narrowest signs are single vertical wedges and the widest are LUGAL and joined signs, as they should be. 20 rows read, nothing odd.

| | Closed half | Both halves | |
|---|---|---|---|
| As frozen, F | -0.13 (-0.20 to -0.07) | -0.12 (-0.16 to -0.08) | |
| As frozen, L | -0.21 (-0.30 to -0.13) | -0.14 (-0.20 to -0.08) | |
| C1 only lines above the median load, F | -0.15 (-0.28 to -0.02) | -0.25 (-0.35 to -0.16) | **held** |
| (below the median) | -0.11 (-0.26 to +0.01) | -0.08 (-0.16 to 0.00) | |
| C2 same first two signs, F | -0.13 (-0.29 to +0.02) | -0.11 (-0.18 to -0.01) | **held**, just |
| C3 one line per wording, F | -0.14 | -0.12 (-0.17 to -0.08) | **held** |
| C4 neighbouring lines' squeeze taken off, F | -0.17 | -0.15 (-0.19 to -0.10) | **held** |
| C5 distance to the second sign, F | -0.24 | -0.23 (-0.30 to -0.17) | **held** |
| C6 loads swapped, F | p 0.001 | p 0.001 | **held** |
| C7 leaving out tablets, F | -0.12 at worst; -0.10 without three | -0.12; -0.11 | **held** |
| C8 last sign well short of the edge, L | -0.10 (-0.21 to +0.05) | -0.06 (-0.15 to +0.03) | **broke** |
| C9 same pairs, L | 71 lines | -0.35 (-0.71 to +0.12), 151 lines | **can't test**, too few |
| C9 one line per wording, L | -0.21 | -0.14 (-0.20 to -0.08) | **held** |

**Verdict by the rule.** The first-sign claim (F) stands. "Squeezed harder near the end" (L) is cut to **can't tell**, because C8 broke. C8 also keeps mostly shorter lines, which makes it a hard test.

## A bigger problem, found afterwards: which lines got in
`load.py` keeps only lines whose signs sit in one row. It drops 725 lines of four or more signs that take a second row or run out of order. **Those include the lines where the scribe ran out of room**, which matter most for "did he see it coming?". Put back (`debunk_wrapped.py`, output `debunk-wrapped.txt`; exploratory, both halves, usual widths fitted afresh):

| Lines | First-sign slope |
|---|---|
| In one row, 1,557 | -0.10 (-0.14 to -0.07) |
| Dropped by the test, 268 usable | +0.02 (-0.04 to +0.10) |
| ... of these, with a true second row, 139 | -0.05 (-0.16 to +0.05) |
| ... of these, a box out of order or out of line, 129 | -0.03 (-0.14 to +0.11) |
| **All 1,825** | **-0.07** (-0.10 to -0.04) |
| All, above the median load, 847 | -0.05 (-0.12 to +0.01) |

- **The effect survives, about a third smaller.** Above the median load it is no longer clear of zero, so C1's comfortable pass depends on which lines were let in.
- **Lines with a second row: can't tell.** The range takes in both no squeeze and the usual amount. The +0.02 for the whole group is lower than either part because the two parts differ in load. Don't read it as "scribes who failed to plan had to wrap".
- **Could leaving them out make the effect by itself?** Made-up lines with nobody planning give 0.00 (-0.04 to +0.04) when each line's shared sign size is set as measured, which is nil. If lines shared as much as half the first sign's scatter, it gives -0.04 (-0.08 to 0.00). So it could make a part of it, not all.

**The safe claim:** the first sign of a line is slightly narrower when more is to come, by a slope of about -0.07 over all lines and -0.10 to -0.13 in lines kept to one row. Asked to fit twice the usual, that is 5 to 9% narrower.

**Still open:** the boxes were drawn by people who could see the whole line. C5 rules out tight boxes, not other habits.

# The same attacks on Haft Tappeh, chosen before running

`debunk_elam.py` runs C1 to C7 and the second-row check, unchanged, on the lines of `../haft-tappeh` (243 lines, 45 tablets, one group only). L isn't tested, as it already couldn't be told there. With so few lines the marks are: **held** if F is -0.04 or lower and the range below 0; **can't test** if F is -0.04 or lower but the range takes in 0; **broke** if F is above -0.04. C2, C4, C5 or C6 breaking means Haft Tappeh no longer supports the claim.

**Results, 25 December 2026** (`debunk-elam.txt`), F: C1 -0.19 (-0.41 to +0.03) **can't test**; C2 -0.23 (-0.40 to -0.06) **held**; C3 -0.10 (-0.18 to -0.02) **held**; C4 -0.14 (-0.24 to -0.05) **held**; C5 -0.16 (-0.30 to -0.04) **held**; C6 p 0.003 **held**; C7 -0.07 at the weakest **held**. All lines, second rows included: -0.07 (-0.16 to -0.01), 311 lines, the same figure as Hilprecht's. Only 4 lines there truly have a second row.

# Is there a use? (`use.py`, `use-result.txt`)
Mark set before running: drop the paper if load explains under 5% of the scatter in width and moves a comparison of two tablets by under a tenth. It explains 6% for middle signs, 13% for the last but one, 22% for the last, and moves comparisons by 15 to 23%. Modest, but not nothing.
