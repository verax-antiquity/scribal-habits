"""Thought of after debunk.md, so exploratory. load.py drops lines that wrap onto a second row or run out of order. Those are just the lines
where the scribe misjudged. Put them back: is the first sign still squeezed? python3 -I debunk_wrapped.py translit.csv"""
import collections, os, re, sys, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import load
from load import tablet, half
from planning import table, c
import debunk
G = collections.defaultdict(dict)
for r in csv.DictReader(open(sys.argv[1], encoding="utf-8"), delimiter=";"):
    b = [float(x) for x in re.findall(r"-?\d+\.?\d*", r["bbox"] or "")]
    if len(b) == 4 and hasattr(load, "box"): b = load.box(b)            # Haft Tappeh gives width and height
    if len(b) != 4 or not (r["charindex"] or "").isdigit() or r["side"] not in ("front", "back") or b[1] <= b[0] or b[3] <= b[2]: continue
    r["x0"], r["x1"], r["y0"], r["y1"] = b; r["i"] = int(r["charindex"]); r["t"] = tablet(r); r["half"] = half(r["t"]); G[r["t"], r["side"], r["column"], r["line"]].setdefault(r["i"], r)
kind = {}; lines = []; count = collections.Counter()
for k, d in G.items():
    v = [d[i] for i in sorted(d)]
    if len(v) < 4: count["under 4 signs"] += 1; continue
    if sorted(d) != list(range(1, len(v)+1)): count["a sign missing"] += 1; continue
    mid = sorted((r["y0"]+r["y1"])/2 for r in v)[len(v)//2]
    one = all(a["x0"] < b["x0"] for a, b in zip(v, v[1:])) and all(r["y0"] < mid < r["y1"] for r in v)
    count["one row" if one else "wrapped or out of order"] += 1; kind[id(v)] = one; lines.append(v)
print(dict(count))
n = collections.Counter(r["charname"] for v in lines for r in v); lines = [v for v in lines if all(n[r["charname"]] >= 5 for r in v)]
col = collections.Counter(c(v) for v in lines); lines = [v for v in lines if col[c(v)] >= 4]
X = debunk.rec(lines, 0)
for r, v in zip(X, lines): r["one"] = kind[id(v)]
print("usable lines", len(X), "wrapped", sum(not r["one"] for r in X))
print("all, F", debunk.rng(X, debunk.F)); print("one row only, F", debunk.rng([r for r in X if r["one"]], debunk.F)); print("wrapped only, F", debunk.rng([r for r in X if not r["one"]], debunk.F))
up = [r for r in X if r["F"][0] > 0]; print("all, above the median load, F", debunk.rng(up, debunk.F))
for o in (True, False): z = [r for r in X if r["one"] == o]; print("one row" if o else "wrapped", "mean load %.2f, mean first-sign squeeze %+.3f" % (sum(r["F"][0] for r in z)/len(z), sum(r["F"][1] for r in z)/len(z)))
# Could dropping the wrapped lines make the whole effect? Upper limit: nobody plans, each line has its own size u, and every line too long for its width wraps.
import random, statistics as st
one = [r for r in X if r["one"]]
b = debunk.F(one); e = [(r["F"][1]-b*r["F"][0], r["sq"]) for r in one]
from planning import table as _t
T = table([r["v"] for r in one]); i = 0; pr = []
for r in one:
    s = T[i:i+len(r["v"])]; i += len(r["v"]); m = [x[3] for x in s[1:-1]]; pr.append((r["F"][0], r["F"][1], st.mean(m)))
def resid(k):
    mx, my = st.mean(p[0] for p in pr), st.mean(p[k] for p in pr); g = sum((p[0]-mx)*(p[k]-my) for p in pr)/sum((p[0]-mx)**2 for p in pr); return [p[k]-my-g*(p[0]-mx) for p in pr]
r1, r2 = resid(1), resid(2); cov = st.mean(a*b_ for a, b_ in zip(r1, r2)); su = max(cov, 0)**.5; s1 = st.pstdev(r1)
print("size shared by a line's signs beyond its load: sd %.3f; first sign's own scatter %.3f" % (su, s1))
rd = random.Random(1); loads = [r["F"][0] for r in X]; share = sum(not r["one"] for r in X)/len(X)
for f, nm in ((su, "no shared size, as measured"), (s1/2, "shared size put at half the first sign's scatter")):
    out = []
    for _ in range(200):
        Z = [(l, rd.gauss(0, f), rd.gauss(0, s1)) for l in loads]; Z.sort(key=lambda z: z[0]+z[1]); K = Z[:int(len(Z)*(1-share))]; out.append(debunk.slope([(l, u+n_) for l, u, n_ in K]))
    out.sort(); print("no planning, longest %.0f%% wrapped, %s: first-sign slope %+.3f (%+.3f to %+.3f)" % (100*share, nm, st.mean(out), out[5], out[194]))
# Which of the 268 truly have a second row? A row break: the next sign starts further left and its middle lies below the last one's bottom edge.
def brk(v): return [i for i, (a, b_) in enumerate(zip(v, v[1:]), 1) if b_["x0"] < a["x0"] and (b_["y0"]+b_["y1"])/2 > a["y1"]]
two = [r for r in X if not r["one"] and brk(r["v"])]; odd = [r for r in X if not r["one"] and not brk(r["v"])]
print("true second row", len(two), "of", len(two)+len(odd), "; signs on the second row, middle value", st.median(len(r["v"])-brk(r["v"])[0] for r in two), "of", st.median(len(r["v"]) for r in two))
print("true second row, F", debunk.rng(two, debunk.F)); print("other, F", debunk.rng(odd, debunk.F))
print("mean load: true second row %.2f, other %.2f" % (st.mean(r["F"][0] for r in two), st.mean(r["F"][0] for r in odd)))
