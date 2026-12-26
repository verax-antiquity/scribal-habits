"""Would the test see cursive misreadings if they were there? python3 -I planted.py edh_data_text.csv
Written 25 December 2026, after the first review: the first run of this kind left no script, so its numbers can't be repeated exactly.
Open half. A share f of the wrong letters, picked at random, is turned into swaps of the 13 cursive pairs (pairs weighted by how common both letters are), at the same find spots.
'Seen' = the bottom of the range for cursive pairs is above 1. 60 tries each."""
import collections, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from load import load
import lookalikes as K
R, _ = load(sys.argv[1]); N, sw, _ = K.swaps([r for r in R if r["half"] == 0]); G = K.groups(); C = [tuple(sorted(p)) for p in sorted(G["cursive"], key=sorted)]
w = [N[a] * N[b] for a, b in C]; e = lambda Q: sum(N[a] * N[b] for a, b in map(tuple, Q)); k = e(G["neutral"]) / e(G["cursive"])
rd = random.Random(3)
def bottom(S, boots=400):
    by = collections.defaultdict(lambda: [0, 0])
    for p, a, b in S: q = frozenset((a, b)); by[p][0] += q in G["cursive"]; by[p][1] += q in G["neutral"]
    v = list(by.values()); g = lambda d: k * sum(x[0] for x in d) / max(1, sum(x[1] for x in d))
    o = sorted(g(rd.choices(v, k=len(v))) for _ in range(boots)); return g(v), o[int(.025 * boots)]
for f in (0, .01, .02, .03):
    out = []
    for _ in range(60):
        S = list(sw)
        for i in rd.sample(range(len(S)), round(f * len(S))): S[i] = (S[i][0],) + rd.choices(C, w)[0]
        out.append(bottom(S))
    print("%.0f%% planted (%d slips): seen %d of 60, middle figure %.2f" % (100 * f, round(f * len(sw)), sum(b > 1 for _, b in out), sorted(g for g, _ in out)[30]))
