"""Second reviewer's attack. python3 -I review2_check.py edh_data_text.csv   Written before running.
W1 The unrelated list may still hold pairs alike in cursive. Purnelle and Mallon are covered; a palaeographer would add C/E, N/R, R/S
   (alike in later Roman cursive and in the scripts that came from it). Move them to cursive. Holds if the top of the range stays below 2.
W2 Same, but the three are dropped from both lists.
W3 Later stones only (dat_jahr_a from 250), where the drafts would be in later cursive; and earlier ones (dat_jahr_e up to 250). Holds as W1; under 100 unrelated slips = can't tell.
W4 The unrelated yardstick without its commonest pairs, dropped one at a time: range of the figure."""
import collections, csv, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lookalikes as K
from load import load, place
import random
D, _ = load(sys.argv[1]); G = K.groups(); M = K.P("CS AX IS"); X = K.P("CE NR RS"); CUR, NEU, CAP = G["cursive"] | M, G["neutral"] - M, G["capital"]
def sw(R): N, s, _ = K.swaps(R); return N, [(p, frozenset((a, b))) for p, a, b in s]
def ratio(N, S, A, B, boots=1000):
    e = lambda Q: sum(N[a] * N[b] for a, b in map(tuple, Q)); k = e(B) / e(A); by = collections.defaultdict(lambda: [0, 0])
    for p, q in S: by[p][0] += q in A; by[p][1] += q in B
    v = list(by.values()); rd = random.Random(1); g = lambda d: k * sum(x[0] for x in d) / max(1, sum(x[1] for x in d))
    o = sorted(g(rd.choices(v, k=len(v))) for _ in range(boots)); return "%.2f (%.2f to %.2f), %d against %d" % (g(v), o[25], o[974], sum(x[0] for x in v), sum(x[1] for x in v))
N, S = sw(D)
print("as in the paper", ratio(N, S, CUR, NEU)); print("W1", ratio(N, S, CUR | X, NEU - X)); print("W2", ratio(N, S, CUR, NEU - X)); print("   the three alone", ratio(N, S, X, NEU - X))
for q in sorted(X, key=sorted): print("   ", "".join(sorted(q)), ratio(N, S, {q}, NEU - X))
print("keys", [k for k in D[0] if k != "L"][:40])
num = lambda s: int(s) if (s or "").strip().lstrip("-").isdigit() else None
for n, R in (("W3 from 250", [r for r in D if (num(r.get("dat_jahr_a")) or -999) >= 250]), ("W3 up to 250", [r for r in D if num(r.get("dat_jahr_e")) is not None and num(r["dat_jahr_e"]) <= 250])):
    if R: n2, s2 = sw(R); print(n, len(R), "texts", len(s2), "slips | cursive", ratio(n2, s2, CUR, NEU), "| with the three", ratio(n2, s2, CUR | X, NEU - X), "| capital", ratio(n2, s2, CAP, NEU))
c = collections.Counter(q for _, q in S); f = lambda B: float(ratio(N, S, CUR, B, 1000).split()[0]); v = [f(NEU - {q}) for q in sorted(NEU, key=lambda q: -c[q])[:20]]; print("W4 one unrelated pair out: %.2f to %.2f" % (min(v), max(v)))
