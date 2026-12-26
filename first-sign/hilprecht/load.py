"""Sign boxes on the Hilprecht tablets (MaiCuBeDa, Homburg and Mara 2023, doi.org/10.11588/data/QSNIQ2, CC BY-SA 4.0).

curl -L -o translit.csv https://heidata.uni-heidelberg.de/api/access/datafile/12790     8.2 MB
python3 -I load.py translit.csv     prints counts, writes rows.csv
Boxes are in pixels: left, right, top, bottom. No scale was found, so compare only within one tablet side.
"""
import collections, csv, hashlib, os, re, sys

SHA = "2495979c0127d72d76824ff6568bac209e0c376409f21bd7d4062c0c83923132"


def tablet(r): return "_".join(r["ID"].split("_")[:2])


def half(t):
    """0 open, 1 closed. By tablet."""
    return int(hashlib.sha256(("clay|" + t).encode()).hexdigest(), 16) % 2


def load(path):
    if hashlib.sha256(open(path, "rb").read()).hexdigest() != SHA: sys.exit("a different version of the file: check before going on")
    R = list(csv.DictReader(open(path, encoding="utf-8"), delimiter=";")); log = []
    def step(name, keep, why):
        nonlocal R
        n = len(R); R = [r for r in R if keep(r)]; log.append(("signs", name, n, len(R), why if n != len(R) else ""))
    def parse(r):
        b = [float(x) for x in re.findall(r"-?\d+\.?\d*", r["bbox"] or "")]
        if len(b) != 4 or not (r["charindex"] or "").isdigit(): return False
        r["x0"], r["x1"], r["y0"], r["y1"] = b; r["i"] = int(r["charindex"]); r["t"] = tablet(r); r["half"] = half(r["t"])
        return b[1] > b[0] and b[3] > b[2]
    step("box and place in the line readable", parse, "a stray semicolon shifted the columns, or an empty box")
    step("front or back", lambda r: r["side"] in ("front", "back"), "edges and stray values")
    seen = set()
    def once(r):
        k = (r["t"], r["side"], r["column"], r["line"], r["i"]); new = k not in seen; seen.add(k); return new
    step("one row per place", once, "the same place in the line given twice: first kept")
    G = collections.defaultdict(list)
    for r in R: G[r["t"], r["side"], r["column"], r["line"]].append(r)
    good = {}
    for k, v in G.items():
        v.sort(key=lambda r: r["i"])
        ok = len(v) >= 3 and [r["i"] for r in v] == list(range(1, len(v) + 1)) and all(a["x0"] < b["x0"] for a, b in zip(v, v[1:]))
        # one row of signs only: every sign overlaps the line's middle
        mid = sorted((r["y0"] + r["y1"]) / 2 for r in v)[len(v) // 2]
        good[k] = ok and all(r["y0"] < mid < r["y1"] for r in v)
    step("in a whole line of 3 or more signs, in one row, left to right", lambda r: good[r["t"], r["side"], r["column"], r["line"]],
         "lines with a sign missing, wrapped or out of order")
    return R, [v for k, v in G.items() if good[k]], log


if __name__ == "__main__":
    R, L, log = load(sys.argv[1])
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rows.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(("file", "step", "rows_in", "rows_out", "reason")); w.writerows(log)
    for l in log: print(l)
    for h in (0, 1): print("half", h, "tablets", len({r["t"] for r in R if r["half"] == h}), "lines", sum(v[0]["half"] == h for v in L), "signs", sum(r["half"] == h for r in R))
