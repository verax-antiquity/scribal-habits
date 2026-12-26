"""Sign boxes on the Haft Tappeh tablets (MaiCuBeDa HT, doi.org/10.11588/data/8TCR5C, CC BY-SA 4.0), read by the same rules as projects/clay-lines.

curl -L -o ht.csv "https://heidata.uni-heidelberg.de/api/access/datafile/24969?format=original"     3.3 MB
python3 -I load.py ht.csv     prints counts, writes rows.csv. No widths are shown.
There is no open half here: every tablet is closed until the test. planning.py is the clay-lines file, unchanged; run it with 'closed'.
"""
import collections, csv, hashlib, os, re, sys

SHA = "e195448bab1d1cc1d2387bbfc762b752266384aaf03b7f780f98ae4b2a525805"


def load(path):
    if hashlib.sha256(open(path, "rb").read()).hexdigest() != SHA: sys.exit("a different version of the file: check before going on")
    R = list(csv.DictReader(open(path, encoding="utf-8"), delimiter=";")); log = []
    def step(name, keep, why):
        nonlocal R
        n = len(R); R = [r for r in R if keep(r)]; log.append(("signs", name, n, len(R), why if n != len(R) else ""))
    def parse(r):
        b = [float(x) for x in re.findall(r"-?\d+\.?\d*", r["bbox"] or "")]                 # here x, y, width, height
        if len(b) != 4 or not (r["charindex"] or "").isdigit(): return False
        r["x0"], r["x1"], r["y0"], r["y1"] = b[0], b[0] + b[2], b[1], b[1] + b[3]
        r["i"] = int(r["charindex"]); r["t"] = r["ID"].rsplit("_", 1)[0].strip(); r["half"] = 1
        return b[2] > 0 and b[3] > 0
    step("box and place in the line readable", parse, "columns shifted, or an empty box")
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
        mid = sorted((r["y0"] + r["y1"]) / 2 for r in v)[len(v) // 2]
        good[k] = ok and all(r["y0"] < mid < r["y1"] for r in v)
    step("in a whole line of 3 or more signs, in one row, left to right", lambda r: good[r["t"], r["side"], r["column"], r["line"]], "lines with a sign missing, wrapped or out of order")
    return R, [v for k, v in G.items() if good[k]], log


if __name__ == "__main__":
    R, L, log = load(sys.argv[1])
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import planning
    n = sum(len(v) for v in planning.lines(sys.argv[1], 1))
    log.append(("signs", "line of 4 or more, every sign type used 5 times, column with 4 such lines", len(R), n, "too short, too rare a sign, or too few lines to compare"))
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rows.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(("file", "step", "rows_in", "rows_out", "reason")); w.writerows(log)
    for l in log: print(l)
