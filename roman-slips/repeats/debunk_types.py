"""Seen while reading the rows (B7), so exploratory: two different slips are mixed. python3 -I debunk_types.py edh_data_text.csv
restart  a word is begun, dropped, and begun again from its first letter: CATILINAE {su} / SUFRAGATUR
overlap  part of a word is given twice inside it: CRESCE / {ce}NTI
word     one or more whole words given twice: ET / {et}"""
import collections, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import debunk as D
from load import load
R, _ = load(sys.argv[1]); H = {h: D.build([r for r in R if r["half"] == h]) for h in (0, 1)}
def kind(x):
    if x["new"]:
        c = x["ends2"]; return "word" if c else "restart"
    return "overlap"
# whether the later copy ends a word: worked out again from the letters
for h in H:
    for x in H[h][0]:
        cut = [y for y in x["r"]["L"] if y[2]]; k = next(j for j, m, t in D.repeats(cut) if t == x["t"] and D.show(cut, j, m) == x["ctx"]); x["ends2"] = k+x["n"] >= len(cut) or cut[k+x["n"]][4]
S = {"open": H[0][0], "closed": H[1][0], "both": H[0][0]+H[1][0]}
for nm, A in S.items():
    print("==", nm)
    for t in ("restart", "overlap", "word"): print(" ", t, D.rng([x for x in A if kind(x) == t]))
print("restarts at a line change, both halves:")
for x in S["both"]:
    if kind(x) == "restart" and x["hit"]: print("  ", x["r"]["hd_nr"], x["ctx"])
clay = lambda x: any(z in x["r"]["material"].lower() for z in ("ton", "blei", "bronze", "glas", "silber", "gold", "eisen", "knochen", "holz", "clay"))
print("material", collections.Counter(x["r"]["material"][:18] for x in S["both"]).most_common(12)); print("B3 with clay, metal, glass, bone and wood left out as well", D.rng([x for x in S["both"] if not clay(x)]))
