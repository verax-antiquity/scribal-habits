"""Would anyone who compares hands by sign width need to allow for how full the line is?
Mark set before running: 'hardly at all' if load explains under 5% of the scatter in sign width AND allowing for it moves a sign's
relative width on a tablet by under a tenth of the usual difference between tablets (middle case).   python3 -I use.py translit.csv"""
import collections, os, statistics as st, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from planning import lines, table
rows = []
for h in (0, 1):
    L = lines(sys.argv[1], h); T = table(L); i = 0
    for v in L:
        for r in v: t, pl, x, y = T[i]; i += 1; rows.append((t, r["charname"], pl, x, y))
def fit(p):
    mx, my = st.mean(a for a, _ in p), st.mean(b for _, b in p); sxx = sum((a-mx)**2 for a, _ in p); sxy = sum((a-mx)*(b-my) for a, b in p); syy = sum((b-my)**2 for _, b in p)
    return sxy/sxx, sxy**2/sxx/syy
B = {}
for pl in ("first", "middle", "last but one", "last"):
    p = [(x, y) for t, n, q, x, y in rows if q == pl]; B[pl], r2 = fit(p); print(f"{pl}: slope {B[pl]:+.3f}, load explains {100*r2:.1f}% of the scatter in width, {len(p)} signs")
print("a full line (load in the top tenth) against a light one (bottom tenth): ", end="")
xs = sorted(x for t, n, q, x, y in rows if q == "middle"); d = xs[int(.9*len(xs))]-xs[int(.1*len(xs))]; print(f"loads differ by {d:.2f} in log, so a middle sign's width by {100*(2.718281828**(B['middle']*d)-1):.0f}%")
for name, pls in (("all but the last sign", ("first", "middle", "last but one")), ("every sign", tuple(B))):
    g = collections.defaultdict(list)
    for t, n, q, x, y in rows:
        if q in pls: g[t, n].append((y, y-B[q]*x))
    F = {k: (st.mean(a for a, _ in v), st.mean(b for _, b in v)) for k, v in g.items() if len(v) >= 3}
    by = collections.defaultdict(list)
    for (t, n), f in F.items(): by[n].append(f)
    by = {n: v for n, v in by.items() if len(v) >= 8}; diff, move = [], []
    for v in by.values():
        for i in range(len(v)):
            for j in range(i): diff.append(abs(v[i][0]-v[j][0])); move.append(abs((v[i][0]-v[j][0])-(v[i][1]-v[j][1])))
    print(f"{name}: {len(by)} signs with 8+ tablets, {len(diff)} pairs of tablets; usual difference {st.median(diff):.3f}, moved by {st.median(move):.3f}, that is {100*st.median(move)/st.median(diff):.0f}%")
