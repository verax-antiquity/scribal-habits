# Two kinds of slip in edited Latin inscriptions

Code and results for [the paper](../papers/two-kinds-of-slip.md). Two questions were asked of the same 80,573 texts:

- `repeats/`: do letters cut twice gather where the line changes?
- `wrong-letters/`: do wrong letters look alike in capitals, or in everyday cursive?

## Run it
Python 3.10 or later. Only the figures need `matplotlib`.

```bash
curl -o edh_data_text.csv https://edh.ub.uni-heidelberg.de/data/download/edh_data_text.csv    # about 60 MB, not included here
python3 reproduce.py edh_data_text.csv                                                        # a few minutes
```

`reproduce.py` runs every script and compares what it prints with the saved results. The scripts stop if the database file is a different version from ours. Its checksum is in `load.py`.

For the figures: `python3 repeats/figure.py` and `python3 wrong-letters/figure.py`.

## What is what
| File | What it is |
|---|---|
| `claims.md` | The plan, with its predictions and pass marks, written before the tested half was opened. Results are added underneath |
| `repeats/linebreak.py` | The test of repeats, as frozen |
| `wrong-letters/as-frozen/` | The test of wrong letters exactly as first run. Its `load.py` misread 3,016 texts |
| `wrong-letters/lookalikes.py` | The same test with the corrected `load.py` |
| `after_test.py`, `debunk*.py`, `ends_check.py`, `review*_check.py`, `btext_check.py` | Later checks. Most have their pass mark written at the top |
| `wrong-letters/planted.py` | Would the test see cursive misreadings if they were there? |
| `wrong-letters/pairs.csv` | All 190 letter pairs: which list, slips found, slips expected |
| `wrong-letters/photos.csv` | The 54 repeats for which the database links a photograph |
| `numbers.csv` | Where each number in the paper comes from |
| `prior_art.csv` | Searches for earlier work, and what was found |
| the other `.txt` files | Saved output of the scripts |

The two folders hold the same `load.py`.

## Data
Epigraphic Database Heidelberg, https://edh.ub.uni-heidelberg.de/ , CC BY-SA 4.0. Fetched 25 December 2026.
