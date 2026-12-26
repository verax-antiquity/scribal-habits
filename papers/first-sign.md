# On cuneiform tablets from the Hilprecht collection and Haft Tappeh, the first sign of a line is slightly narrower when more is to come

*C. J. Tyrie, Verax Antiquity. ORCID [0009-0003-9218-1573](https://orcid.org/0009-0003-9218-1573)*

Preprint, version 1, December 2026.

## Abstract

Cuneiform scribes are said to have judged space well, but we found no measurement of how early in a line that shows. We used boxes drawn by hand round signs on 3D scans of tablets, and compared each sign's width with its usual width on the same side of the same tablet. When the rest of a line needed more room, the first sign was already narrower. Two frozen tests found this: in 601 lines from the Hilprecht collection (slope -0.13, 95% range -0.20 to -0.07) and 243 from Haft Tappeh (-0.11, -0.19 to -0.03). Both left out lines that took a second row. The Hilprecht lines left out show no clear squeeze of their own. With them put back the Hilprecht slope is -0.07 (-0.10 to -0.04), or about 5% narrower for twice the load, and starting further out on the tablet's curved edge doesn't explain it. It holds on tablets of the Ur III period alone. Part of this may be short lines being spread out to fill the width, not full ones being squeezed: over all lines, those with more than the usual load show no clear slope by themselves. Haft Tappeh points the same way, but is too small to settle the matter alone. A second claim, that signs are squeezed harder near the line's end, did not survive. People drew the boxes, and we checked none of them against the pictures. Studies that compare hands by sign width may want to leave out the last signs of a line.

## Introduction

A scribe writing on clay has a fixed width to fill. If a line has much to hold, they can see it coming and write small from the start, or begin as usual and crowd the end.

Those who know tablets have said that scribes managed this well. Taylor (2011) writes of signs spaced out to fill the line, and of scribes experienced in estimating space, though of tablet size. Pisaniello (2022) collects some eighty cases where Hittite scribes seem to have used shorter signs and spellings to fit the right edge, and calls careful planning of the space essential. In one doubtful case he suggests that the scribe "could have estimated the space available to him and the text he had to write" (p. 286). That is the idea tested here, said in passing. He also notes that when a line was too short, scribes often pushed its last sign or word to the edge and left a gap. Beyer (2019, pp. 29-30) notes that the length of horizontal wedges depends strongly on the space available, that a writer had to estimate the length beforehand, and that a miscalculation led to squeezed writing. Cammarosano and others (2014), who measured the angles of wedges in 3D, also name crowding in a line as something that can affect their edges.

These are observations of single cases, mostly at the end of the line. We did not find a measurement of squeezing, or anything about the *first* sign, which is where planning would show. The searches are in `prior_art.csv`. Its absence there doesn't show that nobody has measured it. It would surprise few specialists that scribes had some idea of what was coming. The aim here is to say how much it shows, and where.

## Data

The Mainz Cuneiform Benchmark Dataset gives a box, a reading and a place in the line for signs on pictures of 3D-scanned tablets (Homburg and others 2025). We used two parts, each CC BY-SA 4.0, fetched 25 December 2026:

- **Hilprecht collection, Jena:** 28,745 signs, 62% from the Ur III period (about 2100 to 2000 BC), the rest from other periods. The file marks 83% of the signs as from Sumerian texts and 3% as Akkadian, and leaves the rest blank. Every Ur III sign is marked Sumerian. Most are administrative records.
- **Haft Tappeh, Iran:** 10,671 signs, Middle Elamite period, 1500 to 1400 BC and in Akkadian according to Homburg and others. The file marks nearly all as administrative.

| Step | Hilprecht signs | Haft Tappeh signs |
|---|---|---|
| In the file | 28,745 | 10,671 |
| with a readable box and place | 26,734 | 9,985 |
| on the front or back | 26,706 | 8,984 |
| each place counted once | 26,490 | 8,830 |
| in a whole line of three or more signs, in one row | 15,789 | 4,452 |
| in a line of four or more, all signs used five times or more, four such lines in the column | **6,509** | **1,493** |

The last row is 1,188 lines on 146 tablets, and 243 lines on 45.

## Method

Each kind of sign was given a usual width, and each side of a tablet (or column) its own scale, fitted together. A sign may have a separate usual width at the start of a line. The *load* of a line is the room its other signs would usually take, against the middle line of the same column. The *squeeze* of a sign is how far its width falls from what its kind and column lead one to expect.

The measure is the slope of squeeze on load. At 0, a sign keeps its usual width however much is to come. At -1, signs shrink enough to keep the line the same length. A sign's own width is left out of its load, so it can't count on both sides. Each number is a kind of sign of its own, so a 2 and a 9 have different usual widths. Ranges come from redrawing whole tablets. On made-up tablets where nothing is planned the method gives 0.00 on average.

The Hilprecht tablets were split in two by a fixed rule. One half was explored. Two predictions with pass marks were then fixed, and the other half was opened once. The same program and marks were then fixed for Haft Tappeh before any width there was seen.

## Results

![First sign and load](fig_first_sign.png)

*Figure 1. (a) Lines sorted by how much room the rest of the line needs and put in equal groups. The first sign gets narrower from left to right. Bars are 95% ranges that treat lines as separate. (b) The slope for the first sign, tested several ways. Bars are 95% ranges from redrawing tablets.*

| Prediction | Hilprecht, explored | Hilprecht, closed | Haft Tappeh |
|---|---|---|---|
| **1. The first sign is squeezed** (-0.04 or lower, range below 0) | -0.11 (-0.16 to -0.07) | **-0.13** (-0.20 to -0.07): held | **-0.11** (-0.19 to -0.03): held |
| **2. The last but one is squeezed more than the first** (range below 0) | -0.09 (-0.17 to -0.01) | **-0.21** (-0.30 to -0.13): held, then **failed a later check** | -0.07 (-0.15 to +0.02): can't tell |

Signs got narrower, not shorter. The slope for height is close to zero at both sites.

**The second claim fell.** The last but one sign sits near the curved edge of the tablet. When only lines ending well short of the edge are kept, the difference is -0.06 (-0.15 to +0.03, 512 lines). That check keeps mostly shorter lines, so it is a hard one. But it was chosen beforehand, and we don't claim the effect.

**The test left out the wrong lines.** It kept only lines with all signs in one row. That drops 725 Hilprecht lines of four signs or more which take a second row, or have a box out of order. They include the lines where a scribe ran out of room. We noticed this only after both tests. With them put back:

| Lines | Hilprecht | Haft Tappeh |
|---|---|---|
| In one row | -0.10 (-0.14 to -0.07), 1,557 lines | -0.10 (-0.18 to -0.02), 283 lines |
| Left out by the test | +0.02 (-0.04 to +0.10), 268 lines | +0.07 (-0.12 to +0.26), 28 lines |
| **All** | **-0.07** (-0.10 to -0.04), 1,825 lines on 193 tablets | **-0.07** (-0.16 to -0.01), 311 lines |
| All, above the usual load | -0.05 (-0.12 to +0.01) | -0.07 (-0.28 to +0.12) |

There are more one-row lines here than in the tests (1,188 and 243). A line counts only if its signs come five times or more and its column has four such lines. With lines put back, and the two Hilprecht halves taken together, more lines pass.

The Hilprecht lines set aside show no clear squeeze. Together they differ from the one-row lines by +0.12 (+0.05 to +0.21). But the +0.02 is weak evidence that they lack one. It mixes two kinds of line with very different loads: 139 that truly take a second row (-0.05, -0.16 to +0.05) and 129 others (-0.03, -0.14 to +0.11). Neither is clear of zero. It looks odd that two groups sloping down should slope up together. It can happen when the groups sit at different levels. The lines that ran over were much fuller (load 0.40 on average, against 0.07), yet their first signs were a little wider than usual (+0.03) and the others' a little narrower (-0.03). So one line drawn through both groups goes up, though each goes down. So the squeeze is seen in lines that fitted, and we can't tell for those that ran over. Part of that gap is built in: a line whose first sign wasn't narrowed is likelier to run over. For the same reason the one-row figure is too large, and only the figure over all lines is a fair one.

Over all lines the effect at Hilprecht shrinks by about a third and stays. We take -0.07 as the best figure: with twice the usual load, a first sign about 5% narrower. Haft Tappeh passed its frozen test, but over all lines its range only just clears zero. The matching figure is partly luck, with 311 lines.

Each half of the Hilprecht tablets shows it over all lines: -0.05 (-0.10 to -0.01) in the explored half, -0.08 (-0.13 to -0.04) in the closed one. Nor is it made by lists that open with a count. First signs that aren't numbers give -0.08 (-0.12 to -0.05, 1,250 lines). Numbers give -0.03 (-0.09 to +0.02, 575 lines), which overlaps.

**Ur III tablets only (an added check).** The shapes of signs changed over the centuries, so one usual width for each sign may mix shapes. A review by another AI session asked for the Ur III tablets alone, with widths fitted afresh. The pass mark was fixed before running: the range had to lie below 0. The slope over all lines is -0.06 (-0.09 to -0.02), 1,217 lines on 136 tablets, so it held. The other periods together give -0.10 (-0.20 to -0.04), 473 lines on 50 tablets. Within Ur III, neither the lines below the usual load (+0.02, -0.05 to +0.09) nor those above it (-0.05, -0.11 to +0.02) show a clear slope by themselves.

## What could be wrong

These checks were written down with pass marks before being run. Figures are slopes for the first sign in one-row lines, Hilprecht then Haft Tappeh.

| Way it could be wrong | Hilprecht | Haft Tappeh |
|---|---|---|
| Only short lines being stretched, not long ones squeezed: use lines above the usual load | -0.25, held | -0.19 (-0.41 to +0.03), can't test |
| Formulas: compare only lines with the same first two signs | -0.11 (-0.18 to -0.01), held, just | -0.23, held |
| The same wording counted more than once | -0.12, held | -0.10, held |
| Parts of a tablet written smaller: allow for the lines above and below | -0.15, held | -0.14, held |
| Boxes drawn tighter in crowded lines: use the distance to the second sign | -0.23, held | -0.16, held |
| Luck: swap loads among lines of a column | p = 0.001, held | p = 0.003, held |
| A few tablets: leave out each, or the three that pull hardest | -0.11 at the weakest, held | -0.07 at the weakest, held |

**The curved left edge.** Tablets are curved and the boxes are on flat pictures. A line that starts further left puts its first sign on the curve, where it looks narrower but not shorter, with no planning at all. Fuller lines do start a little further left. This check was asked for in a review by another AI session, and chosen before running it. Slopes are over all lines:

| | Hilprecht | Haft Tappeh |
|---|---|---|
| First sign, as above | -0.07 (-0.10 to -0.04) | -0.07 (-0.16 to -0.01) |
| Where the line starts held still | -0.07 (-0.10 to -0.04) | -0.06 (-0.16 to +0.02) |
| Only lines starting within a quarter sign of the usual place | -0.07 (-0.10 to -0.04), 1,739 lines | -0.06 (-0.18 to +0.04), 221 lines |
| Second sign, away from the edge | -0.11 (-0.14 to -0.08) | -0.05 (-0.14 to +0.03) |

At Hilprecht the edge explains none of it. At Haft Tappeh, where fuller lines start much further left, we can't tell over all lines. In one-row lines the slope there stays just below zero with the start held still (-0.08, -0.18 to -0.01).

Other limits:

- **Signs lost in breaks.** A sign lost at the broken end of a line leaves no trace in the file, so a full line can look light. We don't know how many lines this touches.
- **Stretching or squeezing.** In Ur III records a line is often one entry, such as a count and an item, and not running text cut to fit. Scribes could spread a short entry out to fill the line. The first check above passes only in one-row lines. Over all lines above the usual load, the slope is no longer clear of zero. So part of what we see may be short lines being spread out, which was already known.
- **Leaving out long lines could make part of the effect.** In made-up lines where nobody plans, dropping the longest gives a slope of 0.00, or -0.04 if we suppose that lines differ a good deal in overall sign size.
- **Boxes, not pictures.** People who could see the whole line drew the boxes. Nobody has checked a sample against the pictures.
- **Knowing isn't planning.** A scribe copying a text, or writing a daily formula, would know what was coming without planning anything.
- **Scribes aren't named**, so we can't say whether some planned more than others.

## Discussion

The first sign carries a small trace of what follows it. That fits the view that scribes had the line in mind before starting, and gives it a size: about 5% at twice the load. That size rests on the Hilprecht tablets. Haft Tappeh, several centuries later and boxed by someone else, passed the same frozen test and points the same way, but has too few lines to stand alone.

The practical use concerns the other end of the line, and the advice is partly Beyer's already. They conclude (pp. 29-30) that wedge length can't be decisive for telling hands apart, because it depends on the space available. What we add is a size for that, for the width of whole signs, by place in the line. In one-row Hilprecht lines, load explains 3% of the scatter in width for the first sign, 6% for middle signs, 13% for the last but one and 22% for the last. Allowing for it changes the difference between two tablets in a sign's relative width by 15% in the middle case, or 23% if last signs are used. So a study that measures signs would do well to leave out the last one or two of each line, or allow for load. We have not shown that this improves the telling of hands, since no scribes are named here.

**A suggestion from the author, not tested here.** Scribes may have had a simple aid for even writing: a square wooden frame on short legs, strung with a grid of threads, standing just above the clay. The small change in the first sign would then be no plan at all, but an unconscious feel for the length of the line. Private notes, written without the frame, may have been cramped and tiny.

Scribes did use string on clay. Rulings were usually made with the stylus, but sometimes with string, mostly in the borders of Neo-Assyrian prisms (Taylor 2011, p. 15), and a guide to cuneiform writing technique also names slats and cords (CDLI wiki). Those are lines pressed into the clay, many of them much later than our tablets, and not a frame standing above it. Frames strung with threads are known from later scribes, who pressed the page on them to mark its lines. Examples are a board from Iran or Turkey of the 17th or 18th century (Metropolitan Museum 1973.1) and one made in 1979 in the Syriac tradition (Vanderbilt University). We know of no such frame for clay, after a short search. Very even spacing between lines, or signs starting at regular places across them, would fit the idea without proving it.

**Did scribes also choose shorter spellings?** A companion study of Akkadian texts looked for that. Many nouns could be written with word-signs, alone or with sound-signs added, or spelled out entirely in sound-signs. At line end the same noun, in the same kind of text, was written with word-signs 2.9 points less often than elsewhere (95% range 2.3 to 3.4 less; 36,963 nouns at line end, in 9,174 texts). Most of that drop comes from royal inscriptions, and in the middle case there is no difference. So it shows no sign that word-signs were chosen to save space there (Tyrie, in preparation). It didn't measure physical space, and phrases that usually end a line could affect it. Most of its texts are later than our tablets and of other kinds, so the two results neither confirm nor contradict each other.

## Conclusion

On these tablets the first sign of a line is slightly narrower when the rest of the line needs more room: about 5% at twice the load. The Hilprecht tablets show it in both halves and in the Ur III period alone, and Haft Tappeh points the same way. It fits scribes having some idea of the line's length before they started. It doesn't show that they planned it, and part of it may be short lines being spread out. The next step is to check a sample of the boxes against the pictures.

## Use of AI tools

Claude (Anthropic) chose the question, wrote the predictions and the analysis code, ran the tests, made the figure and drafted the text, under the author's general direction. Other Claude sessions tried to break the result and reviewed the drafts. One of them, working on the author's companion study of Akkadian, reviewed the draft of 27 December 2026, and the check on Ur III tablets was added in response. None of this is peer review, and the paper has not been peer reviewed. The author read the draft, and the idea of a threaded frame in the Discussion is the author's own. No specialist has checked the analysis, the references or the tablets. The author is responsible for the paper's content.

## Data and code

Code, results and a copy of both data files: https://github.com/verax-antiquity/scribal-habits, in `first-sign`. `reproduce.py` there reruns every script and compares the output with the saved results. Code is under the MIT licence.


- Hilprecht: https://doi.org/10.11588/data/QSNIQ2, file 12790, sha256 `2495979c...3132`. Haft Tappeh: https://doi.org/10.11588/data/8TCR5C, file 24969, sha256 `e195448b...5805`. Full checksums are in the two `load.py` files.
- **Hilprecht** (`hilprecht/`): `planning.py` is the frozen test. `debunk.py`, `debunk_wrapped.py` and `debunk_elam.py` are the checks, the last for Haft Tappeh. `edge_check.py` is the check on the curved edge, `period_check.py` the Ur III tablets, `review2_check.py` the set-aside lines, halves and numbers, `use.py` the figures for hands, `figure.py` the figure.
- **Haft Tappeh** (`haft-tappeh/`): its plan, the same test and its result.
- `numbers.csv` traces each number.
- The data files, and tables made from them, are under CC BY-SA 4.0.

## Transparency

- **Plan:** fixed in `claims.md` on 25 December 2026, for each site before its closed lines were opened.
- **Seen before:** the explored half in full, with two versions of the measure tried. For Haft Tappeh, three sample rows and counts.
- **Changes from the plan:** none to the tests. Putting back the lines with a second row was thought of afterwards, and it lowered the figure we report. The check on the curved edge came from a review of the first draft, the figures for set-aside lines, halves and numbers from a second, and the Ur III check from a third. The figures for hands were also added afterwards, with a mark set before running.
- **Earlier work:** every search is in `prior_art.csv`. Pisaniello was read in full, pp. 28-30 of Beyer and pp. 8 and 15 of Taylor directly, and the rest through summaries.
- **Software:** Python 3, standard library for the tests; numpy for the check on the curved edge, numpy and matplotlib for the figure.

## References

- Beyer, W. (2019). *The Identification of Scribal Hands on the basis of an Old Assyrian Archive.* Thesis, Universität Hamburg. https://ediss.sub.uni-hamburg.de/handle/ediss/8815 (pp. 28-30 read directly, other parts through a summary)
- Cammarosano, M., Müller, G. G. W., Fisseler, D., and Weichert, F. (2014). Schriftmetrologie des Keils. Dreidimensionale Analyse von Keileindrücken und Handschriften. *Die Welt des Orients* 44, 2-36. https://unora.unior.it/retrieve/handle/11574/247523/246383/Cammarosano%20et%20al_2014_Schriftmetrologie%20des%20Keils.pdf (read through a summary)
- Cuneiform Digital Library Initiative. Cuneiform writing techniques. CDLI wiki. https://cdli.ox.ac.uk/wiki/cuneiform_writing_techniques (the passage on rulings read directly, 27 December 2026)
- Homburg, T., Ahlborn, L., Bruhn, K.-C., and Mara, H. (2025). The Mainz Cuneiform Benchmark Dataset Series: Sign Annotations of 3D Rendered Tablets. *Journal of Open Archaeology Data* 13, 22. https://doi.org/10.5334/joad.172 (read through a summary)
- Metropolitan Museum of Art. Board for ruling paper, 1973.1. https://www.metmuseum.org/toah/works-of-art/1973.1 (read through a search summary)
- Pisaniello, V. (2022). Writing at margins: Strategies for adjusting cuneiform writing towards the right edge of Hittite tablets. *Aula Orientalis* 40/2, 267-291. https://www.ub.edu/ipoa/wp-content/uploads/2022/11/20222AuOr04Pisaniello.pdf (read in full)
- Taylor, J. (2011). Tablets as Artefacts, Scribes as Artisans. In *The Oxford Handbook of Cuneiform Culture*, 5-31. https://keibi.uni-tuebingen.de/Record/KEI00114887 (pp. 8 and 15 read directly, other parts through a summary)
- Tyrie, C. J. (in preparation). Word-signs and sound-signs in Akkadian: an atlas of spelling choice in the Oracc corpus, mostly first millennium BC. Draft, December 2026.
- Vanderbilt University. Manuscript ruling frame, made by Eliyo Öztaş, 1979. https://gallery.library.vanderbilt.edu/items/show/2560 (read directly, 27 December 2026)
