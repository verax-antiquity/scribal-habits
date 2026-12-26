"""Reviewer's attacks. python3 -I review_check.py edh_data_text.csv
Written before running. Both halves together; cursive = the 13 pairs plus C/S A/X I/S.
V1 The yardstick may be swollen by corrections of several letters at once (<ABC=XYZ> is lined up letter by letter).
   Keep only corrections of one letter. Holds if the top of the cursive range stays below 2.
V2 The yardstick may be swollen by wrong endings (S for M is grammar, not misreading). Keep only slips inside a word,
   neither first nor last letter, on top of V1. Holds as V1.
V3 Letters echoed from within two places either side, dropped on top of V2. Holds as V1.
V4 The 'about 1%' leaves out pairs that are alike in cursive but were set aside as sound or capitals. Count them.
"""
import collections, os, random, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lookalikes as K
from load import load, place
D, _ = load(sys.argv[1]); G = K.groups(); MAL = K.P("CS AX IS")
CUR, CAP, NEU, TRI = G["cursive"] | MAL, G["capital"], G["neutral"] - MAL, K.P("PT PC BL")
f = lambda x: x.replace("V", "U")
# mark which corrections are single-letter: blank out the others before parsing, so letters() sees them as plain text as cut
def singles(t): return re.sub(r"<([^<>=]*)=([^<>]*)>", lambda m: m[0] if len(re.sub(r"[^A-Za-z]", "", m[1])) == 1 == len(re.sub(r"[^A-Za-z]", "", m[2])) else m[2], t)
from load import letters
def collect(mode):
    N, S = collections.Counter(), []
    for r in D:
        L = r["L"] if mode == 0 else letters(singles(r["atext"]))
        q = [(f(x[1]), f(x[2]), x[4]) for x in L if x[3] and len(x[1]) == 1 and len(x[2]) == 1]
        bad = {i for i, x in enumerate(q) if x[0] != x[1]}
        ex = {k for i in bad if i + 1 < len(q) and q[i][:2] == q[i + 1][:2][::-1] for k in (i, i + 1)}
        for i, (m, c, w) in enumerate(q):
            inner = not w and i + 1 < len(q) and not q[i + 1][2]
            if mode >= 2 and not inner: continue
            N[m] += 1
            if i not in bad or i in ex or m not in K.LET or c not in K.LET: continue
            if mode >= 3 and c in [x[1] for x in q[max(0, i - 2):i] + q[i + 1:i + 3]]: continue
            S.append((place(r), frozenset((m, c))))
    return N, S
def ratio(N, S, A, B, boots=1000):
    e = lambda Q: sum(N[a] * N[b] for a, b in map(tuple, Q)); k = e(B) / e(A); by = collections.defaultdict(lambda: [0, 0])
    for p, q in S: by[p][0] += q in A; by[p][1] += q in B
    v = list(by.values()); rd = random.Random(1); g = lambda d: k * sum(x[0] for x in d) / sum(x[1] for x in d)
    o = sorted(g(rd.choices(v, k=len(v))) for _ in range(boots))
    return "%.2f (%.2f to %.2f), %d against %d" % (g(v), o[25], o[974], sum(x[0] for x in v), sum(x[1] for x in v))
for m, n in enumerate(("as in the paper", "V1 one-letter corrections", "V2 and inside words", "V3 and not echoed")):
    N, S = collect(m)
    print(f"{n}: {len(S)} slips | cursive {ratio(N, S, CUR, NEU)} | capital {ratio(N, S, CAP, NEU)} | three pairs {ratio(N, S, TRI, NEU)}")
    c = collections.Counter(q for _, q in S)
    print("   commonest unrelated:", ", ".join("".join(sorted(q)) + " %d" % k for q, k in c.most_common() if q in NEU)[:150])
    if m == 0:
        for name, Q in (("set aside as sound", K.SOUND), ("capital list", CAP)): print("V4", name, sum(c[q] for q in Q - (CUR if name[0] == "s" else set())), [("".join(sorted(q)), c[q]) for q in sorted(Q, key=lambda q: -c[q])][:45])
