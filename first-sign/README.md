# The first sign of a cuneiform line

Code and results for [the paper](../papers/first-sign.md): is the first sign of a line already narrower when more is to come?

- `hilprecht/`: tablets of the Hilprecht collection, Jena. The test, and all later checks for both sites
- `haft-tappeh/`: the same test at a second site
- `data/`: the two source files, compressed and otherwise unchanged

## Run it
Python 3.10 or later. `edge_check.py` needs `numpy`, the figure needs `matplotlib` too.

```bash
pip install -r ../requirements.txt
python3 reproduce.py
```

`reproduce.py` unpacks the data, runs every script and compares what it prints with the saved results. The scripts stop if a data file is not the version we used.

For the figure, unpack the files with `xz -dk data/*.xz`, then `python3 hilprecht/figure.py data/hilprecht-12790.csv data/haft-tappeh-24969.csv`.

## What is what
| File | What it is |
|---|---|
| `claims.md` | The plan, with predictions and pass marks, written before the tested lines were opened. Results are added underneath |
| `load.py`, `planning.py` | The test, exactly as frozen. `planning.py` is the same file in both folders. A few comments use an old working name, `clay-lines`, which is now `hilprecht/` |
| `debunk.md` | Ways the result could be wrong, with pass marks set before running, and what happened |
| `debunk.py`, `debunk_elam.py` | Those checks, for each site |
| `debunk_wrapped.py` | The lines left out by the test, put back. The best figure, -0.07, comes from here |
| `edge_check.py`, `period_check.py`, `review2_check.py` | The curved edge; Ur III tablets alone; the set-aside lines, halves and numbers |
| `use.py` | What it means for comparing hands |
| `numbers.csv` | Where each number in the paper comes from |
| `rows.csv` | How many signs each step left out, and why |
| `prior_art.csv` | Searches for earlier work, and what was found |
| the `.txt` files | Saved output of the scripts |

`claims.md` for Haft Tappeh has had the working name replaced by "Hilprecht". Nothing else in either plan was changed.

## Data
Mainz Cuneiform Benchmark Dataset (Homburg, Ahlborn, Bruhn and Mara 2025, https://doi.org/10.5334/joad.172), CC BY-SA 4.0.

| File | From | sha256, unpacked |
|---|---|---|
| `hilprecht-12790.csv.xz` | https://doi.org/10.11588/data/QSNIQ2, file 12790 | `2495979c0127d72d76824ff6568bac209e0c376409f21bd7d4062c0c83923132` |
| `haft-tappeh-24969.csv.xz` | https://doi.org/10.11588/data/8TCR5C, file 24969 | `e195448bab1d1cc1d2387bbfc762b752266384aaf03b7f780f98ae4b2a525805` |

These files, and the tables made from them here, are under CC BY-SA 4.0. The code is MIT.
