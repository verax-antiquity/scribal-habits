"""The attacks in debunk.md. python3 -I debunk.py edh_data_text.csv"""
import collections, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lookalikes as K
from load import load, place
D, _ = load(sys.argv[1]); P = K.P; ALL = {frozenset((a, b)) for a in K.LET for b in K.LET if a < b}
TRI = P("PT PC BL"); G = K.groups(); CUR, CAP, NEU = G["cursive"], G["capital"], G["neutral"]
# H = {"open": [r for r in D if r["half"] == 0], "closed": [r for r in D if r["half"] == 1], "both": D}
PRE = {}
def swaps(name):
    '''counts for a half or both, optionally without one province'''
    if not PRE:
        g = collections.defaultdict(list)
        for r in D: g[r['half'], r['provinz']].append(r)
        for k, v in g.items(): PRE[k] = K.swaps(v)[:2]
    h, p = name; N, sw = collections.Counter(), []
    for (a, b), (n, w) in PRE.items():
        if (h == 'both' or a == (h == 'closed')) and b != p: N.update(n); sw += w
    return N, sw
def ratio(R, pairs, base, boots=1000, seed=1):
    N, sw = swaps(R); e = lambda Q: sum(N[a]*N[b] for a, b in map(tuple, Q)); ep, eb = e(pairs), e(base); by = collections.defaultdict(lambda: [0, 0])
    for s in sw:
        q = frozenset(s[1:]); by[s[0]][0] += q in pairs; by[s[0]][1] += q in base
    v = list(by.values()); rd = random.Random(seed); o = []
    f = lambda d: (sum(x[0] for x in d)/ep)/(sum(x[1] for x in d)/eb)
    for _ in range(boots): o.append(f(rd.choices(v, k=len(v))))
    o.sort(); return f(v), o[int(.025*boots)], o[int(.975*boots)], sum(x[0] for x in v), sum(x[1] for x in v)
sh = lambda t: "%.2f (%.2f to %.2f), %d slips against %d" % t
UP = set("BDEFHILMNPRT"); ROUND = set("CGOQS"); STRAIGHT = set("AEFHILMNTX")
MAL = P("CS AX IS")
for nm in ('open', 'closed', 'both'):
    R = (nm, None)
    print("\n==", nm); print("E1 cursive", sh(ratio(R, CUR, NEU)), "| capital", sh(ratio(R, CAP, NEU)), "| three pairs", sh(ratio(R, TRI, NEU)))
    print("E2 with C/S A/X I/S", sh(ratio(R, CUR | MAL, NEU-MAL)), "| those three alone", sh(ratio(R, MAL, NEU-MAL)), "| E/U alone", sh(ratio(R, P("EU"), NEU-MAL)))
    stem = {q for q in NEU-MAL if q <= UP}; rest = NEU-MAL-stem; print("E3 other upright pairs (%d)" % len(stem), sh(ratio(R, stem, rest)), "| three pairs on that yardstick", sh(ratio(R, TRI, rest)), "| P/T and B/L only against the upright pairs", sh(ratio(R, P("PT BL"), stem)), "| P/C alone", sh(ratio(R, P("PC"), rest)))
    a = {q for q in NEU-MAL if len(q & ROUND) == 1 and len(q & STRAIGHT) == 1}; b = ALL-CAP-CUR-MAL
    print("E4a round against straight (%d)" % len(a), sh(ratio(R, CUR | MAL, a)), "| E4b all other pairs", sh(ratio(R, CUR | MAL, b)))
    core = P("AR EN ES")|MAL; print("E6 only A/R E/N E/S C/S A/X I/S", sh(ratio(R, core, NEU-MAL)))
R = ("both", None); t = [(ratio(("both", p), CUR | MAL, NEU-MAL, 400), ratio(("both", p), CAP, NEU-MAL, 400), p) for p in {r["provinz"] for r in D}]
print("\nE5 without one province, each in turn (%d): cursive %.2f to %.2f, highest top %.2f; capital lowest bottom %.2f" % (len(t), min(x[0][0] for x in t), max(x[0][0] for x in t), max(x[0][2] for x in t), min(x[1][1] for x in t)))
t = [(ratio(R, CUR-{q}, NEU-MAL), "".join(q)) for q in CUR]; print("E6 without one cursive pair: %.2f to %.2f, highest top %.2f" % (min(x[0][0] for x in t), max(x[0][0] for x in t), max(x[0][2] for x in t)))
N, sw = swaps(R); c = collections.Counter(frozenset(s[1:]) for s in sw); k = sum(c[p] for p in NEU-MAL)/sum(N[a]*N[b] for a, b in map(tuple, NEU-MAL))
print("pairs, both halves (found, expected at the neutral rate):", ", ".join("%s %d/%.1f" % ("".join(sorted(q)), c[q], k*N[tuple(q)[0]]*N[tuple(q)[1]]) for q in sorted(CUR | MAL | P("EU"), key=lambda q: -c[q])))
for h in ("open", "closed"): print("C/S", h, sh(ratio((h, None), P("CS"), NEU-MAL)), "| A/X", sh(ratio((h, None), P("AX"), NEU-MAL)))
N, sw = swaps(("both", None)); r = ratio(("both", None), CUR | MAL, NEU-MAL); print("wrong letters in all %d; cursive pairs above the neutral rate: %.0f, at most %.0f by the top of the range" % (len(sw), r[3]*(1-1/r[0]), r[3]*(1-1/r[2])))
