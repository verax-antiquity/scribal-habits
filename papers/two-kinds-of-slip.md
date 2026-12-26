# Two kinds of slip in edited Latin inscriptions: repeats follow the line, wrong letters follow the capitals

*C. J. Tyrie, Verax Antiquity. ORCID [0009-0003-9218-1573](https://orcid.org/0009-0003-9218-1573)*

Preprint, version 1, December 2026.

## Abstract

What do mistakes on Roman stones say about how the text got there? We counted two kinds that modern editors mark in 80,573 texts of the Epigraphic Database Heidelberg. It is a count of editors' marks, not of the stones themselves. Half the find spots were explored, and predictions were tried on the other half.

**Repeats**, where a few letters stand twice, gather where the line changes: 46 of 106 in the tested half, 3.1 times fair chance (95% range 2.4 to 4.0). Stricter comparisons made later agree. **Wrong letters** follow the shapes of capitals. Letters alike in capitals were swapped 11.8 times as often as unrelated letters (9.3 to 14.9) when first tested, and 11.3 times after a fault in our program was put right. For letters alike in everyday cursive the figures were 1.07 and 1.17, not clearly different from 1. How far they could be from 1 depends on which letters are called alike.

So, going by editors' marks, a repeat is more believable at a line change, and an odd single letter is more likely a capital look-alike. This doesn't decide whether drafts were in cursive.

*An AI model, Claude, did most of this work, and no specialist in inscriptions has checked it. See "Use of AI tools".*

## Introduction

A Roman inscription usually passed through three steps: a draft, a layout on the stone and the cutting (Purnelle 1991, after Mallon). Each could go wrong in its own way, so slips may show what was happening. Two ideas about them are old.

**The line.** A stone may read *Crescecenti* for *Crescenti*, with the second *ce* starting a new line. Purnelle shows three stones where a word is begun at the end of a line and begun again on the next, such as *pa / parentes*. He says the line end played a decisive part, and blames whoever laid out the text, not the cutter. Barchi (2023) finds that about 18% of oddly doubled consonants stand where a line break splits the word. For the Dead Sea Scrolls, Tigchelaar (2017) lists ten places where the last word of a line seems to be repeated at the start of the next, and counts five as certain. None of them compares the number with chance.

**The draft.** Mallon argued that drafts were generally in cursive, and that some odd letters on stones are cursive letters misread. Susini accepted the steps, but held that a draft could be in capitals (in Purnelle 1991). Edmondson (2015) writes that not all of Mallon's conclusions are now accepted. Mallon's best cases are single stones, often with whole groups of letters garbled. **We don't test those, and this paper is no verdict on his theory.** It asks something narrower and more practical: when an editor meets one odd letter, which kind of look-alike is the better guess?

Purnelle gives examples of both kinds of misreading: E for F or C for G from capitals, A for R or C for S from cursive. The database described by Adamik (2021) codes wrongly cut letters apart from spelling, but that paper doesn't split them by shape. We did not find a count of either kind of slip over many stones set against what chance would give. The searches are listed with the code. Mallon's main book (1957) could not be read.

## Data

We used the text file of the Epigraphic Database Heidelberg (CC BY-SA 4.0, last updated in 2021, fetched 25 December 2026). Editors use these marks:

| Editor's mark | Means |
|---|---|
| `{T}` | letter cut by mistake |
| `<T=I>` | the stone has I, the editor reads T |
| / | a new line starts |
| [..] | lost or restored: never counted here |
| (..) | abbreviation filled out: not on the stone, never counted |


| Step | Left |
|---|---|
| Records | 82,450 |
| with a text | 81,975 |
| with at least one sure letter | **80,573** |
| **Repeats:** runs of letters cut by mistake | 1,763 |
| that repeat the letters beside them, two or more | **213** |
| **Wrong letters:** one letter standing for another, among the 20 tested | 4,382 |
| without letters that only changed places (RI for IR) | **4,157** |

Of the other runs cut by mistake, 579 repeat one letter and 971 repeat nothing. Single letters were left out, because doubling a letter can be a way of spelling. U and V count as one letter. K, Y and Z were too rare. Of the 4,157 wrong letters, 380 come from longer corrections, such as `<TIO=IIO>`, matched letter by letter when both sides are the same length. Leaving them out changes little (below). A find spot, not a text, is the unit when ranges are worked out.

## Method

**Repeats.** What counts is the *join* between the two copies: is it a change of line? Lines tend to break between words and syllables, and repeats are often words and syllables too, so a plain share would flatter the result. Each join was compared with joins of the same kind on the same stone: whether a new word starts there, and whether the letters around it are vowels or consonants. This is "fair chance". It took away about half of the effect first seen. In full: for each of the kinds of join we took the share, over all texts, that are line changes, then scaled those shares so that they add up to the number of line changes the stone really has. The figure given is line changes found among repeats, divided by the sum of these chances.

**Wrong letters.** Every pair of letters was put on one of four lists:

- **Alike in cursive:** 13 pairs, A/R, E/N, P/C, P/T, A/D, A/P, A/C, A/I, C/I, G/H, B/L, Q/U and E/S. Twelve rest on what editors say about the letter forms of the Bath and Vindolanda tablets, and E/S on Mallon (1978). Two are weak. The Bath page calls E and N easily confused "to a modern eye", though it also describes an N that resembles E. Q/U rests on a joined *ui* that can look like *q*.
- **Alike in capitals:** 28 pairs, from published lists and by shared strokes. K/R was on the list too, but never came up.
- **Swapped by sound or spelling,** such as E/I and B/V: left out.
- **Unrelated:** the other 122 pairs, or 120 once two were moved (below). This list is our own judgement, and the results depend on it.

All 190 pairs, with their list, slips found and slips expected, are in `pairs.csv`.

For each list we counted slips per chance of a slip, given how common both letters are, and divided by the figure for unrelated pairs. A value of 1 means no more than unrelated letters. When 1% of slips were turned into random cursive swaps, the test saw it in 58 tries of 60, and with none planted in 0.

**Both.** Texts were split in two by find spot, the same way for both questions. One half was explored. Predictions and pass marks were fixed, and the other half was then tried. The prediction for cursive was a ceiling set beforehand: the top of the range must fall below 2. Ranges are the middle 95% of 2,000 redraws of whole find spots, with replacement.

**How firm each result is:**

| Result | Standing |
|---|---|
| Wrong letters, first run | A fair test: fixed beforehand, run once |
| Wrong letters, corrected program | Same pass marks, but on a half already opened. Not a fresh test |
| Repeats, all three predictions | Fixed beforehand and run once. But how many slips of each kind that half held, and its wrong letters, were already known. Where slips stood in the line was not |
| Everything else, both halves together | Exploratory |

Many checks were run and no allowance was made for their number, so single ranges in the exploratory part should be read loosely.

## Result 1: repeats gather at the line change

<p style="break-after:avoid"><img src="fig_slips.png" alt="How often slips fall at a change of line" style="max-width:78%;max-height:none"></p>

*Figure 1. 213 repeats and 4,334 wrong letters (all letters, in texts of more than one line, so not the same count as in the table above). How often each kind of slip falls at a change of line, against fair chance (1). Bars are 95% ranges. The slash is the line change, and braces mark the letters the editor takes as cut by mistake.*

| Prediction | Explored half | Tested half | |
|---|---|---|---|
| Repeats gather at line changes (1.5 or more, range above 1) | 2.3 (1.7 to 3.1), 31 of 107 | **3.1** (2.4 to 4.0), 46 of 106 | held |
| Inside words too (3 or more, range above 1.5) | 8.7 (5.1 to 12.6) | **10.4** (5.9 to 15.6), 14 of 55 | held, but too high: see below |
| Wrong letters don't (top of range below 1.25) | 0.81 (0.70 to 0.93) | **0.96** (0.84 to 1.09) | held as written, **failed inside words** |

Over both halves the figure for repeats is 2.7 (2.2 to 3.3).

**Stricter comparisons.** DeepSeek and Gemini, asked to criticise a draft, questioned whether fair chance was strict enough. These marks were written before running, on both halves:

| Repeats compared with | At a line change | Expected | Times expected |
|---|---|---|---|
| Joins of the same kind (as tested) | 77 of 213 | 28.5 | 2.7 (2.2 to 3.3) |
| Joins with the same two letters either side | 77 of 213 | 28.9 | 2.7 (2.1 to 3.3) |
| The same, inside words | 29 of 116 | 3.1 | 9.4 (6.4 to 13.3) |
| Other joins of the same kind on the same stone | 73 of 206 | 21.1 | 3.5 (2.6 to 4.7) |

**It is the join, not the neighbourhood.** Editors may look harder near a line end, or stones may be damaged there. Then line changes should gather at the outer ends of a repeat as well. A later Claude session chose this check before running it, on both halves:

| Place | At a line change | Against fair chance |
|---|---|---|
| Start of the first copy | 18 of 211 | 0.6 (0.3 to 0.9) |
| **Join between the copies** | **77 of 213** | **2.7** (2.2 to 3.3) |
| End of the second copy | 14 of 209 | 0.6 (0.3 to 0.8) |

Figures below 1 are partly automatic, since a line that has just changed won't change again two letters later.

**Inside words the first figure is too high.** Wrong letters inside words gather at line changes a little as well (1.45, 1.19 to 1.73). Either fair chance is set low there, or something real happens. Set directly against wrong letters inside words, repeats inside words gather 6.5 times as often (4.5 to 9.1). That is fair only if whatever moves the wrong letters moves repeats by the same factor, which we can't check. We give it as the cautious figure, not a better estimate.

**Three slips are mixed together.** This was seen while reading the cases, after the test:

| Kind | Example | At a line change | Against fair chance |
|---|---|---|---|
| Part of a word, twice inside it | *CRESCE / {ce}NTI* | 29 of 116 | about 6.5, as above |
| A word begun, then begun again | *CATILINAE {su} / SUFRAGATUR* | 19 of 28 | 2.3 (1.6 to 3.2) |
| Whole words | *ET / {et}* | 29 of 69 | 1.7 (1.2 to 2.2) |

The second kind is Purnelle's. It fits a decision to begin the word afresh and not split it. The first is more consistent with losing the place, and we found no example of it discussed. The cases were sorted once, by a rule in the code. Nobody has sorted them a second time. For the last two kinds the explored half alone shows no clear effect.

## Result 2: wrong letters follow the capitals

<p style="break-after:avoid"><img src="fig_pairs.png" alt="Swaps by kind of pair" style="max-width:100%;max-height:none"></p>

*Figure 2. 4,157 wrong letters. (a) How often letters are swapped, against unrelated letters (1). Bars are 95% ranges. (b) Each cursive pair: found, and expected if the letters were unrelated.*

The program that read the file mishandled 3,016 texts. We found this after the wrong-letter test, corrected it and ran the test again on the same half. The repeats were tested with the corrected program only.

| Prediction, tested half | As frozen | Corrected | |
|---|---|---|---|
| Cursive pairs: top of range below 2 | 1.07 (0.72 to 1.47) | **1.17** (0.83 to 1.52), 55 slips | held |
| Capital pairs: bottom of range above 5 | 11.8 (9.3 to 14.9) | **11.3** (9.1 to 14.3), 833 slips | held |
| P/T, P/C and B/L: at least 2, range above 1 | 3.5 (1.4 to 6.2) | **3.5** (1.8 to 5.9), 14 slips | held |

The third was predicted because these pairs had stood out in the explored half.

**The size depends on the lists.** All figures are for both halves:

| Which pairs count as cursive | Against unrelated letters |
|---|---|
| The 13, and three more of Mallon's pairs (C/S, A/X, I/S) that we had wrongly called unrelated | **1.20** (0.97 to 1.44) |
| Without Q/U | 1.22 (0.99 to 1.46) |
| Without Q/U and E/N | 1.30 (1.07 to 1.57) |
| Only corrections of one letter | 1.25 (1.01 to 1.50) |
| The 16, redrawing letter pairs as well as find spots | 1.20 (0.65 to **2.08**) |
| Three commonly swapped "unrelated" pairs moved to cursive (C/E, N/R, R/S) | 1.54 (1.29 to 1.79) |

The last is a deliberately hostile choice, made after seeing which unrelated swaps are commonest.

**The cursive figure is the shaky one.** The pairs differ so much from each other that a few of them could move it. When pairs are redrawn too, the top of the range is 2.08, just past our ceiling of 2, so that check **failed**. We can't say there is an excess, and can't rule out a doubling. Capital pairs stay at about 12 to 13 throughout, and hold up to the same redrawing (12.1, 6.2 to 22.0).

**Without the unrelated list at all.** If any letter could be swapped for any other, by how common each is, capital pairs would make up 17% of slips. They make up 45%. The 13 cursive pairs would make up 11%, and make up 3%.

**The average hides a split.** C/S, P/T, B/L and P/C have 64 slips where 15 are expected. A/I, I/S, E/S and C/I have 61 where 71 are. A/R, the pair most often cited, has 14 where 10 are.

These don't add up to the excess below, because the pairs that came less often than expected cancel part of it.

**How many slips is that?** With our lists, the 16 pairs have 155 slips where 129 are expected: about 26 more, or 48 at the top of the first range. Some pairs alike in cursive were set aside because they also swap by sound or look alike in capitals: E/U, B/D and C/T, 66 slips together. If every one of those were a cursive misreading, the total would be about 2%. P/R (114 slips) and I/L (361) are alike in capitals and may be in cursive too. This method can't split them.

## What could be wrong

These checks were written down with pass marks before being run, by Claude sessions that had not done the earlier work. Figures are for both halves.

| Repeats: way it could be wrong | Result | |
|---|---|---|
| Same wording counted twice | 2.7 (2.2 to 3.3) | held |
| A few places carry it | 2.6 at the lowest | held |
| Only whole words, easily noticed | Part-word repeats, 5.1 (3.6 to 7.4) | held |
| Luck: random joins of the same kind on the same stones | 77 real against 34 on average, none of 5,000 drawings reached 77 | held |
| Editors notice short repeats more readily at a line change | Repeats of four letters or more, 2.3 (1.5 to 3.2) | held |
| Wrong letters gather there too, inside words | 1.45 (1.19 to 1.73) | **failed** |

| Wrong letters: way it could be wrong | Cursive figure | |
|---|---|---|
| The unrelated list was our own judgement: only round against straight letters | 1.15 (0.89 to 1.47) | held |
| The same, against all pairs on neither list | 0.34 (0.26 to 0.43), but swaps by sound swamp this one | held, weakly |
| One province carries it | Leaving out each of 102: range never above 1.54 | held |
| Weak pairs hide a real effect: a shorter list, plus Mallon's | 1.22 (0.92 to 1.57) | held |
| Wrong endings and echoes of nearby letters swell the unrelated pairs | 1.13 (0.75 to 1.64) without them | held |

By date, looked at afterwards, the cursive figure is 1.30 (0.92 to 1.69) on texts ending by AD 250 and 0.83 (0.54 to 1.27) on later ones.

Other limits:

- **Editors decide what is a slip.** They mark what they notice, and may be readier to mark a slip they can explain. They know capitals well, so some of the capital result may be theirs and not the cutters'. This is the most serious limit, and only looking at stones can settle it.
- **It doesn't show that drafts weren't cursive.** A cursive draft read rightly, or turned into good capitals by whoever laid out the text, leaves no trace here.
- **Badly garbled stones** are where Mallon's best cases lie. So are groups of letters read as one: he took an M on a stone from Serpa for FIL in the draft (in Encarnação 2019). Counts of single slips say little about either. Letters left out, which Mallon (1978) relied on, are not tested.
- **Older and later cursive differ in shape.** One list serves for both.
- **Few cases.** Repeats are rare, 213 in some 80,000 texts, and the split into three kinds rests on 28 to 116 each.
- **Kinds of object.** Leaving out pieces listed as clay, metal, glass, bone or wood gives 2.5 (2.0 to 3.1) for repeats, but the material is blank for 127 of the 213.
- **Text, not stones.** The database also gives each text in capitals, as it stands on the stone. Set against that column, 208 of the 213 repeats stand twice, with the line change where we have it. In the other five, damage hides part of one copy. None disagrees. The author compared four by eye, and all four agreed. That checks our reading of the marks, not the editors'. No photograph was looked at. The database links photographs for 54 of the 213 repeats, 18 of them at a line change, so this can be done. They are listed in `photos.csv`. The links we tried were refused or dead.

## Discussion

The two slips behave differently on the same stones. Repeats are tied to the change of line. Wrong letters, on the whole, are not, and are tied to the shapes of capitals. That is consistent with slips at two moments: one when the maker moved down a line, another when he was looking at capitals. Purnelle's division of labour would allow for it, since the cutter worked from capitals painted or scratched on the stone. Our counts don't show it.


<p style="break-after:avoid">For an editor:</p>

- **A doubtful repeat** at the start of a line is more believable as a mistake than one in mid-line. A word begun again and a syllable written twice should be kept apart, since they point to different moments.
- **An odd letter** is more likely a capital look-alike, if it isn't a matter of sound or spelling. Capital pairs make up 1,866 of the 4,157. A cursive misreading is worth considering for P/T, B/L and perhaps C/S, and needs more than a single letter to support it.

For the argument about drafts, this says only that the ordinary run of single wrong letters is not where to look for proof. Mallon may well be right.

## Conclusion

Among the slips that editors mark on Latin inscriptions, repeated letters gather where the line changes, and wrong letters mostly swap letters that look alike as capitals. The first result held up against stricter comparisons, and the second against redrawing the letter pairs. The figure for cursive look-alikes stays uncertain. The next step is to look at photographs of the stones.

## Use of AI tools

Claude (Anthropic) chose the questions, wrote the analysis code, ran the tests, made the figures and drafted the text, under the author's general direction. Other Claude sessions tried to break the results. DeepSeek and Gemini were used to criticise a draft, and the stricter comparisons, one of which failed, were added in response. The author compared four of the repeats with the database's own text. No specialist has checked the analysis, the references or the stones. The paper has not been peer reviewed. The author is responsible for its content.

## Data and code

The file is `edh_data_text.csv`, https://edh.ub.uni-heidelberg.de/data/download/edh_data_text.csv, sha256 `2346db8c1b578ae09c00f29222fe852b420c502bf80265a62d06e7aa2645643f`. The random draws start from fixed seeds, given in the code.

Code and tables: https://github.com/verax-antiquity/scribal-habits, in `roman-slips`. Code is under the MIT licence.

- **Repeats** (`repeats/`): `linebreak.py` is the frozen test; `after_test.py`, `debunk.py`, `debunk_types.py` and `ends_check.py` the later checks.
- **Wrong letters** (`wrong-letters/`): `lookalikes.py` holds the lists and the test; `debunk.py` and `review_check.py` to `review5_check.py` and `btext_check.py` the checks; `planted.py` the planted test.
- `pairs.csv`, `photos.csv` and `numbers.csv` hold every pair, the photographs and where each number comes from. Tables made from the data carry its licence, CC BY-SA 4.0.

## Transparency

- **Plans:** fixed in writing on 25 December 2026, before its question was asked of the closed half. The two share one closed half. Wrong letters came first, so when repeats were tested, counts of each kind of slip there and the pairs of wrong letters had been seen, but not where slips stood in the line.
- **Seen before:** the explored half in full. E/S was added to the cursive list after a first run on that half.
- **Changes from the plans:** for wrong letters, the corrected program and the three pairs moved, both after the closed half was opened. For repeats, none to the test. The 6.5, the three kinds and the check on the outer ends came afterwards.
- **Merged:** this paper joins two drafts. On joining them, the Bath and Vindolanda pages were opened in the original, not through a summary. That showed the weakness of E/N and Q/U, and `review4_check.py` was written for it. No verdict changed.
- **Criticism by AI:** DeepSeek and Gemini criticised the merged draft. The stricter comparisons, the redrawing of pairs, the count against letter frequency and the table of standing were added for them. One check failed and is reported.
- **Dropped first:** two other questions of the same file, whether crossbars were cut in a second pass and where letters were left out.
- **Software:** Python 3, standard library; matplotlib for the figures.

## References

- Adamik, B. (2021). Romanization and Latinization of the Roman Empire in the light of data in the Computerized Historical Linguistic Database of Latin Inscriptions of the Imperial Age. *Journal of Latin Linguistics* 20(1), 1-19. https://doi.org/10.1515/joll-2021-2016 (read through a summary)
- Barchi, S. (2023). At the margins of the Latin-Greek writing koiné: special cases of geminatio consonantium. Abstract, Sixth Workshop on Computational Latin Dialectology. https://nytud.hu/wp-content/uploads/2023/06/WCLD_6_2023_Programme_with_abstracts_Final.pdf (read through a summary)
- Edmondson, J. (2015). Inscribing Roman Texts: Officinae, Layout, and Carving Techniques. In C. Bruun and J. Edmondson (eds), *The Oxford Handbook of Roman Epigraphy*, 111-130. https://www.academia.edu/9578796/ (part read through a summary)
- Encarnação, J. d' (2019). Errori d'interpretazione della minuta su epigrafi della Lusitania occidentale. In A. Sartori and F. Gallo (eds), *L'errore in epigrafia*, 115-127. https://baes.uc.pt/handle/10316/88719 (read through a summary)
- Epigraphic Database Heidelberg. https://edh.ub.uni-heidelberg.de/
- Mallon, J. (1978). Analyses. *Scrittura e civiltà* 2, 35-43. https://heyjoe.fbk.eu/index.php/scrciv/article/download/6773/6774/6775 (read through a summary)
- Purnelle, G. (1991). La faute du graveur. Talk in *Faculté ouverte. Entretiens sur l'Antiquité gréco-romaine*, Université de Liège, 30 January 1991. 29 pp. https://orbi.uliege.be/handle/2268/34808 (read in full)
- *Roman Inscriptions of Britain* online. Bath: Handwriting, https://romaninscriptionsofbritain.org/tabsulis/handwriting . Vindolanda: *Tabulae Vindolandenses* I, analysis of the letter-forms, https://romaninscriptionsofbritain.org/tabvindol/vol-I/introduction/ch4-d (both searched in the original for every remark on letters that look alike)
- Tigchelaar, E. (2017). Dittography and Copying Lines in the Dead Sea Scrolls: Considering George Brooke's Proposal about 1QpHab 7:1-2. In A. Feldman, M. Cioată and C. Hempel (eds), *Is There a Text in This Cave?*, 293-307. Leiden: Brill. https://lirias.kuleuven.be/server/api/core/bitstreams/1ec3e01b-b76c-4412-832a-be6545186ae2/content (author's copy; sections 1, 4.3 and 5 read)
