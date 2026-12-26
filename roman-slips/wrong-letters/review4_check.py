"""After reading the Bath and Vindolanda pages in the original (26 December 2026). python3 -I review4_check.py edh_data_text.csv
Q/U rests only on a joined "ui" that can look like q, not on u alone; E/N is a confusion "to a modern eye". Written before running:
R1 without Q/U (on neither list). R2 without Q/U and E/N. Both halves, Mallon's C/S A/X I/S in, as in the paper. Holds if the top of the range stays below 2.
R3 the frozen closed-half figure without Q/U. Same mark.
R4 R1 with the hostile three (C/E N/R R/S) counted as cursive."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lookalikes as K, collections, random
from load import load
D, _ = load(sys.argv[1]); G = K.groups(); M, X, QU, EN = K.P("CS AX IS"), K.P("CE NR RS"), K.P("QU"), K.P("EN"); C, U, CAP = G["cursive"] | M, G["neutral"] - M, G["capital"]
def sw(R): N, s, _ = K.swaps(R); return N, [(p, frozenset((a, b))) for p, a, b in s]
def ratio(N, S, A, B, boots=2000):
    e = lambda Q: sum(N[a] * N[b] for a, b in map(tuple, Q)); k = e(B) / e(A); by = collections.defaultdict(lambda: [0, 0])
    for p, q in S: by[p][0] += q in A; by[p][1] += q in B
    v = list(by.values()); rd = random.Random(1); g = lambda d: k * sum(x[0] for x in d) / max(1, sum(x[1] for x in d))
    o = sorted(g(rd.choices(v, k=len(v))) for _ in range(boots)); return "%.2f (%.2f to %.2f), %d slips" % (g(v), o[int(.025*boots)], o[int(.975*boots)], sum(x[0] for x in v))
N, S = sw(D); c = collections.Counter(q for _, q in S)
print("as in the paper, both halves:", ratio(N, S, C, U)); print("R1 without Q/U:", ratio(N, S, C - QU, U)); print("R2 without Q/U and E/N:", ratio(N, S, C - QU - EN, U))
n, s = sw([r for r in D if r["half"] == 1]); print("closed half, as in the paper:", ratio(n, s, G["cursive"], G["neutral"])); print("R3 closed half without Q/U:", ratio(n, s, G["cursive"] - QU, G["neutral"]))
print("R4 with the hostile three:", ratio(N, S, (C - QU) | X, U - X)); print("capital:", ratio(N, S, CAP, U)); print("Q/U slips", c[frozenset("QU")], "E/N", c[frozenset("EN")])
