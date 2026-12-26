"""Did the scribe plan the line? When a line has much to fit in, is it squeezed from its first sign, or only later on?
python3 -I planning.py translit.csv open|closed [count]
1. Each sign type gets a usual width, each tablet column its own scale (additive fit on log width, signs with 5 or more uses).
2. LOAD of a line: log of the sum of its signs' usual widths, against the median line of the same column.
3. SQUEEZE of a sign: log width left over after sign type and column.
4. Slope of squeeze on load, by place: first sign, middle, last but one, last. 0 = not squeezed, -1 = squeezed enough to keep the line length.
The last sign is shown but not used: a curved or overrun right edge can cut its box short.
Taking a sign's own width out of the load stops a sign from counting on both sides (see OWN below). Ranges by redrawing tablets."""
import collections, math, os, random, statistics as st, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from load import load


def lines(path, h, shuffle=None):
    R, L, _ = load(path); L = [v for v in L if v[0]["half"] == h and len(v) >= 4]
    n = collections.Counter(r["charname"] for v in L for r in v)
    L = [v for v in L if all(n[r["charname"]] >= 5 for r in v)]
    col = collections.Counter(c(v) for v in L)
    return [v for v in L if col[c(v)] >= 4]


def c(v): return v[0]["t"], v[0]["side"], v[0]["column"]


def table(L, key="x"):
    nm = lambda v, i, r: r["charname"] + ("|1" if i == 0 and firsts[r["charname"]] >= 5 else "")   # a sign may have its own usual width at the line start
    firsts = collections.Counter(v[0]["charname"] for v in L)
    W = [(c(v), nm(v, i, r), math.log(r[key+"1"] - r[key+"0"])) for v in L for i, r in enumerate(v)]
    A, B = collections.defaultdict(float), collections.defaultdict(float)
    for _ in range(12):
        for D, i, O, j in ((A, 0, B, 1), (B, 1, A, 0)):
            g = collections.defaultdict(list)
            for w in W: g[w[i]].append(w[2] - O[w[j]])
            for k, x in g.items(): D[k] = st.mean(x)
    use = {id(v): sum(math.exp(B[nm(v, i, r)]) for i, r in enumerate(v)) for v in L}
    med = collections.defaultdict(list)
    for v in L: med[c(v)].append(use[id(v)])
    out = []
    for v in L:
        m = st.median(med[c(v)]); k = len(v)
        for i, r in enumerate(v):
            own = math.exp(B[nm(v, i, r)])                 # OWN: load made by the OTHER signs only
            load_ = math.log((use[id(v)] - own) / max(m - own, .2 * m))
            sq = math.log(r[key+"1"] - r[key+"0"]) - A[c(v)] - B[nm(v, i, r)]
            place = "last" if i == k-1 else "first" if i == 0 else "last but one" if i == k-2 else "middle"
            out.append((v[0]["t"], place, load_, sq))
    return out


def control(L, n=40, plant=None, seed=2):
    """Widths redrawn: usual width of the sign, times the column's scale, times a leftover drawn from the same column. Nothing is planned.
    plant: squeeze every sign but the last by this slope on the real load."""
    rnd = random.Random(seed); T = table(L); res = collections.defaultdict(list); i = 0; fit = []
    for v in L:
        for r in v:
            _, _, ld, sq = T[i]; i += 1; res[c(v)].append(sq); fit.append((r, c(v), ld, math.log(r["x1"] - r["x0"]) - sq))
    out = []
    keep = [r["x1"] for r, *_ in fit]
    for _ in range(n):
        for r, k, ld, f in fit: r["x1"] = r["x0"] + math.exp(f + rnd.choice(res[k]) + (plant or 0) * ld)
        by = collections.defaultdict(list)
        for t, pl, x, y in table(L): by[pl].append((x, y))
        out.append(slope(by["first"]))
    for (r, *_), x in zip(fit, keep): r["x1"] = x
    q = sorted(out); print(f"made-up tablets, planted {plant or 0:+.2f}: first-sign slope averages {st.mean(out):+.3f}, from {q[0]:+.3f} to {q[-1]:+.3f}")


def slope(p):
    mx, my = st.mean(x for x, _ in p), st.mean(y for _, y in p)
    return sum((x-mx)*(y-my) for x, y in p) / sum((x-mx)**2 for x, _ in p)


def run(L, boots=600, seed=1, key="x"):
    T = table(L, key); by = collections.defaultdict(lambda: collections.defaultdict(list))
    for t, pl, x, y in T: by[t][pl].append((x, y))
    ts = sorted(by); rnd = random.Random(seed); P = ("first", "middle", "last but one", "last")
    est = {p: slope([z for t in ts for z in by[t][p]]) for p in P}; B = collections.defaultdict(list)
    for _ in range(boots):
        d = rnd.choices(ts, k=len(ts)); s = {p: slope([z for t in d for z in by[t][p]]) for p in P}
        for p in P: B[p].append(s[p])
        B["late minus first"].append(s["last but one"] - s["first"])
    est["late minus first"] = est["last but one"] - est["first"]
    print(f"{len(L)} lines, {len(ts)} tablets")
    for p in P + ("late minus first",):
        q = sorted(B[p]); print(f"  {p}: {est[p]:+.3f} ({q[int(.025*boots)]:+.3f} to {q[int(.975*boots)]:+.3f})")
    return est


if __name__ == "__main__":
    L = lines(sys.argv[1], {"open": 0, "closed": 1}[sys.argv[2]])
    if len(sys.argv) > 3: print(len(L), "lines", len({v[0]["t"] for v in L}), "tablets"); sys.exit()
    print("width"); run(L)
    print("height, for comparison"); run(L, key="y")
    if sys.argv[2] == "open": control(L); control(L, plant=-.12); print("Ur III only"); run([v for v in L if v[0]["Time_period"].startswith("Ur III")])
    if sys.argv[2] == "open": print("lines not starting with a number"); run([v for v in L if not v[0]["charname"].split("_")[0] in ("DISZ", "MIN", "ESZ5", "LIMMU", "IA2", "ASZ", "U")])
