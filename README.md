# scribal-habits

Code, results and papers on how ancient and medieval scribes and stonecutters worked, measured from published texts. By C. J. Tyrie, Verax Antiquity.

| Paper | Folder | DOI |
|---|---|---|
| [Two kinds of slip in edited Latin inscriptions: repeats follow the line, wrong letters follow the capitals](papers/two-kinds-of-slip.md) | [`roman-slips`](roman-slips/) | [10.5281/zenodo.25662489](https://doi.org/10.5281/zenodo.25662489) |
| [On cuneiform tablets from the Hilprecht collection and Haft Tappeh, the first sign of a line is slightly narrower when more is to come](papers/first-sign.md) | [`first-sign`](first-sign/) | [10.5281/zenodo.25662149](https://doi.org/10.5281/zenodo.25662149) |

More papers may be added, each with a folder of its own.

This repository is archived at [10.5281/zenodo.25662142](https://doi.org/10.5281/zenodo.25662142).

## What was not done
- No stone, tablet or manuscript was looked at. The Roman paper counts marks made by modern editors, and the cuneiform paper uses boxes that others drew round signs on pictures of tablets.
- No specialist has checked the work, and it has not been peer reviewed.
- Most of it was done by an AI model, Claude. Each paper has a "Use of AI tools" section that says what was done by which AI.

## Layout
- `papers/`: the papers in markdown, with their figures
- `roman-slips/`: code and results for the Roman paper
- `first-sign/`: code, results and data for the cuneiform paper

Each folder has its own README. Start there.

## Licence
- **Code:** MIT, see `LICENSE`.
- **Papers:** CC BY 4.0.
- **Tables made from the Epigraphic Database Heidelberg:** CC BY-SA 4.0, because the database is. This covers every `.csv` and `.txt` in `roman-slips/` that holds its texts or counts.
- **Mainz Cuneiform Benchmark Dataset files, and tables made from them:** CC BY-SA 4.0. This covers `first-sign/data/` and every `.csv` and `.txt` in `first-sign/` that holds its signs or counts.
