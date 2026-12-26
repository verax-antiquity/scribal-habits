"""The attacks in debunk.md. python3 -I debunk.py translit.csv"""
import collections, math, os, random, statistics as st, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from planning import lines, table, slope, c
P = sys.argv[1]
H = {h: lines(P, h) for h in (0, 1)}

def rec(L, h):
    """one record a line: tablet, column, first/late (load, squeeze), names, all (place, load, squeeze)"""
    T = table(L); i = 0; out = []
    for v in L:
        s = T[i:i+len(v)]; i += len(v)
        out.append(dict(t=v[0]["t"], col=c(v), h=h, v=v, n=[r["charname"] for r in v], F=(s[0][2], s[0][3]), E=(s[-2][2], s[-2][3]), y=st.mean((r["y0"]+r["y1"])/2 for r in v), sq=st.mean(x[3] for x in s[:-1])))
    return out

def groupdemean(X, k):
    g = collections.defaultdict(list)
    for r in X: g[k(r)].append(r)
    return g

def est(X, key, by=None):
    """slope of squeeze on load; by: compare only inside groups"""
    p = [r[key] for r in X]
    if by:
        g = collections.defaultdict(list)
        for r in X: g[by(r)].append(r[key])
        p = [(x-st.mean(a for a, _ in v), y-st.mean(b for _, b in v)) for v in g.values() if len(v) >= 3 for x, y in v]
    d = sum(x*x for x, _ in p) if by else None
    return slope(p) if not by else sum(x*y for x, y in p)/d

def rng(X, f, n=500, seed=1):
    g = groupdemean(X, lambda r: r["t"]); ts = sorted(g); q = []; r = random.Random(seed)
    for _ in range(n):
        try: q.append(f([z for t in r.choices(ts, k=len(ts)) for z in g[t]]))
        except (ZeroDivisionError, st.StatisticsError): pass
    q.sort(); return f"{f(X):+.3f} ({q[int(.025*len(q))]:+.3f} to {q[int(.975*len(q))]:+.3f}), {len(X)} lines, {len(ts)} tablets"

D = {h: rec(H[h], h) for h in H}; S = {"closed": D[1], "both": D[0]+D[1]}
F = lambda X: est(X, "F"); Ld = lambda X: est(X, "E") - est(X, "F")
if __name__ == "__main__":
    allw = sorted((r["x1"]-r["x0"], r["charname"], c(v), r["line"]) for h in H for v in H[h] for r in v)
    print("narrowest", allw[:5]); print("widest", allw[-5:])
    for q in random.Random(5).sample(S["both"], 20): print("row", q["col"], q["v"][0]["line"], " ".join(q["n"]), [round(r["x1"]-r["x0"]) for r in q["v"]], "load %.2f first %.2f" % q["F"])
    for nm, X in S.items():
        print("\n==", nm); print("as frozen F", rng(X, F)); print("as frozen L", rng(X, Ld))
        up = [r for r in X if r["F"][0] > 0]; dn = [r for r in X if r["F"][0] < 0]
        print("C1 above median F", rng(up, F)); print("C1 below median F", rng(dn, F))
        pair = lambda r: (r["h"], *r["n"][:2]); n = collections.Counter(map(pair, X)); Y = [r for r in X if n[pair(r)] >= 3]
        print("C2 same first two signs F", rng(Y, lambda Z: est(Z, "F", pair)))
        seen = set(); U = []
        for r in X:
            k = r["t"], tuple(r["n"])
            if k not in seen: seen.add(k); U.append(r)
        print("C3 one per wording F", rng(U, F))
        g = collections.defaultdict(list)
        for r in X: g[r["col"]].append(r)
        N = []
        for v in g.values():
            v.sort(key=lambda r: r["y"])
            for i, r in enumerate(v):
                nb = [v[j]["sq"] for j in (i-1, i+1) if 0 <= j < len(v)]; N.append({**r, "F": (r["F"][0], r["F"][1]-st.mean(nb)), "E": (r["E"][0], r["E"][1]-st.mean(nb))})
        print("C4 minus neighbours' squeeze F", rng(N, F))
        # C5 pitch: distance between the left edges of the first two signs, fitted with column and first-sign type
        W = [(r["col"], (r["h"], r["n"][0]), math.log(r["v"][1]["x0"]-r["v"][0]["x0"])) for r in X]; A, B = collections.defaultdict(float), collections.defaultdict(float)
        for _ in range(12):
            for Dd, i, O, j in ((A, 0, B, 1), (B, 1, A, 0)):
                q = collections.defaultdict(list)
                for w in W: q[w[i]].append(w[2]-O[w[j]])
                for k, x in q.items(): Dd[k] = st.mean(x)
        C5 = [{**r, "F": (r["F"][0], w[2]-A[w[0]]-B[w[1]])} for r, w in zip(X, W)]
        print("C5 distance to the second sign F", rng(C5, F))
        rd = random.Random(3); hit = [0, 0]; f0, l0 = F(X), Ld(X)
        for _ in range(1000):
            Z = []
            for v in g.values():
                p = list(range(len(v))); rd.shuffle(p); Z += [{"F": (v[j]["F"][0], r["F"][1]), "E": (v[j]["E"][0], r["E"][1])} for r, j in zip(v, p)]
            hit[0] += F(Z) <= f0; hit[1] += Ld(Z) <= l0
        print("C6 loads swapped inside columns: p F %.3f, L %.3f" % tuple((a+1)/1001 for a in hit))
        ts = sorted({r["t"] for r in X}); lo = {t: F([r for r in X if r["t"] != t]) for t in ts}; w3 = sorted(ts, key=lambda t: -lo[t])[:3]
        print("C7 leave one tablet out F: %+.3f to %+.3f; without %s %+.3f" % (min(lo.values()), max(lo.values()), w3, F([r for r in X if r["t"] not in w3])))
        far = {k: max(r["v"][-1]["x1"] for r in v) for k, v in g.items()}; med = {k: st.median(z["x1"]-z["x0"] for r in v for z in r["v"]) for k, v in g.items()}
        print("C8 last sign well short of the edge L", rng([r for r in X if r["v"][-1]["x0"] < far[r["col"]]-1.5*med[r["col"]]], Ld))
        pe = lambda r: (r["h"], *r["n"][-3:-1]); n2 = collections.Counter(map(pe, X)); both = [r for r in X if n[pair(r)] >= 3 and n2[pe(r)] >= 3]
        print("C9 same pairs L", rng(both, lambda Z: est(Z, "E", pe)-est(Z, "F", pair))); print("C9 one per wording L", rng(U, Ld))
