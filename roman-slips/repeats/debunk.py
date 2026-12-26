"""The attacks in debunk.md. python3 -I debunk.py edh_data_text.csv"""
import collections, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import linebreak as K
from load import load, place

def meant(cut, k):
    v = lambda x: (x[1] or x[2])[0] in K.VOW
    return (cut[k][4], v(cut[k-1]), v(cut[k]), v(cut[k+1]) if k+1 < len(cut) else None)

def repeats(cut):
    """as K.events, with details: joint, size, text, first letter of the earlier copy"""
    i = 0
    while i < len(cut):
        if cut[i][1] != "" or not cut[i][3]: i += 1; continue
        j = i
        while j+1 < len(cut) and cut[j+1][1] == "" and cut[j+1][3]: j += 1
        n = j-i+1; t = "".join(x[2] for x in cut[i:j+1])
        if n > 1:
            for a, b, jt in ((i-n, i, i), (j+1, j+1+n, j+1)):
                if a >= 0 and b <= len(cut) and "".join(x[2] for x in cut[a:b]) == t: yield jt, n, t; break
        i = j+1

def build(R):
    """fair chance of every slip, as in linebreak.run, by letters cut (repeats) and letters meant (wrong letters)"""
    n, b = [collections.Counter() for _ in (0, 1)], [collections.Counter() for _ in (0, 1)]; S = []
    for r in R:
        cut = [x for x in r["L"] if x[2]]
        br = [cut[k][0] != cut[k-1][0] for k in range(1, len(cut))]
        if not any(br): continue
        S.append((r, cut, br, sum(br)))
        for q, f in enumerate((K.kind, meant)):
            for k in range(1, len(cut)): kd = f(cut, k); n[q][kd] += 1; b[q][kd] += br[k-1]
    rate = [{k: b[q][k]/n[q][k] for k in n[q]} for q in (0, 1)]; A, W = [], []
    for r, cut, br, B in S:
        rep = list(repeats(cut)); sw = [k for k in range(1, len(cut)) if cut[k][3] and len(cut[k][1]) == 1 and len(cut[k][2]) == 1 and cut[k][1] != cut[k][2] and {cut[k][1], cut[k][2]} != {"U", "V"}]
        for q, f, L in ((0, K.kind, [(k, m, t) for k, m, t in rep]), (1, meant, [(k, 1, "") for k in sw])):
            if not L: continue
            ks = [f(cut, k) for k in range(1, len(cut))]; sc = B/sum(rate[q][k] for k in ks)
            for k, m, t in L:
                kd = f(cut, k); jump = cut[k][0]-cut[k-1][0]; same = [br[i-1] for i in range(1, len(cut)) if ks[i-1] == kd]
                w = [cut[i][4] for i in range(max(0, k-m), min(len(cut), k+m))]                     # word starts in both copies
                ends = k+m >= len(cut) or cut[k+m][4]; starts = cut[k-m][4]
                part = "whole word" if cut[k][4] and starts and ends and sum(w[:m]) == 1 else "more than a word" if sum(w) > 1 or m > 8 else "part of a word"
                (A if q == 0 else W).append(dict(r=r, p=place(r), hit=br[k-1], fair=min(1, sc*rate[q][kd]), new=kd[0], n=m, t=t, jump=jump, same=same, part=part,
                    wording="".join(x[2] for x in cut[max(0, k-m-12):k+m+12]), ctx=show(cut, k, m)))
    return A, W

def show(cut, k, m):
    o = ""
    for i in range(max(0, k-m-14), min(len(cut), k+m+12)):
        if i and cut[i][0] != cut[i-1][0]: o += " " + "/"*(cut[i][0]-cut[i-1][0]) + " "
        elif cut[i][4]: o += " "
        o += ("{%s}" % cut[i][2].lower()) if cut[i][1] == "" else cut[i][2]
    return o.replace("}{", "")

def R(v): f = sum(x["fair"] for x in v); return sum(x["hit"] for x in v)/f if f else float("nan")
def rng(v, w=None, boots=2000, seed=1):
    g = collections.defaultdict(lambda: ([], []))
    for x in v: g[x["p"]][0].append(x)
    for x in w or []: g[x["p"]][1].append(x)
    ks = sorted(g); rd = random.Random(seed); f = (lambda a, b: R(a)/R(b)) if w else (lambda a, b: R(a)); o = []
    for _ in range(boots):
        d = [g[k] for k in rd.choices(ks, k=len(ks))]; o.append(f([x for z in d for x in z[0]], [x for z in d for x in z[1]]))
    o.sort(); return "%.2f (%.2f to %.2f), %d of %d at a line change" % (f(v, w), o[int(.025*boots)], o[int(.975*boots)], sum(x["hit"] for x in v), len(v))

if __name__ == "__main__":
    D, _ = load(sys.argv[1]); H = {h: build([r for r in D if r["half"] == h]) for h in (0, 1)}
    S = {"open": H[0], "closed": H[1], "both": (H[0][0]+H[1][0], H[0][1]+H[1][1])}
    for nm, (A, W) in S.items():
        print("\n==", nm); print("as frozen R", rng(A)); inn, wi = [x for x in A if not x["new"]], [x for x in W if not x["new"]]
        print("inside words R", rng(inn)); print("B9 wrong letters inside words", rng(wi)); print("   wrong letters at the start of a word", rng([x for x in W if x["new"]]))
        print("B1 repeats inside words / wrong letters inside words", rng(inn, wi)); print("   all repeats / all wrong letters", rng(A, W))
        print("B2 no jumps", rng([x for x in A if x["jump"] <= 1]), "| jumps:", sum(x["jump"] > 1 for x in A))
        seen = set(); U = []
        for x in A:
            if x["wording"] not in seen and not any(z in (x["r"]["i_gattung_sort_en"]+x["r"]["denkmaltyp"]).lower() for z in ("instrument", "stamp", "stempel", "owner", "artist", "herstell", "produc")): U.append(x)
            seen.add(x["wording"])
        print("B3 one per wording, no small objects", rng(U)); print("   kinds", collections.Counter(x["r"]["i_gattung_sort_en"] for x in A).most_common(6))
        pr = collections.Counter(x["r"]["provinz"] for x in A); lo = {p: R([x for x in A if x["r"]["provinz"] != p]) for p in pr}; print("B4 without one province: %.2f (without %s) to %.2f" % (min(lo.values()), min(lo, key=lo.get), max(lo.values())), pr.most_common(4))
        top = [p for p, _ in collections.Counter(x["p"] for x in A).most_common(3)]; print("   without three find spots", rng([x for x in A if x["p"] not in top]))
        for q in ("part of a word", "whole word", "more than a word"): print("B5", q, rng([x for x in A if x["part"] == q]))
        rd = random.Random(4); o = sum(x["hit"] for x in A); sm = [sum(rd.choice(x["same"]) for x in A) for _ in range(5000)]; print("B6 random joins of the same kind from the same stone: average %.1f, most %d, real %d, p %.4f" % (sum(sm)/5000, max(sm), o, (sum(s >= o for s in sm)+1)/5001))
        print("B8 four letters or more", rng([x for x in A if x["n"] >= 4])); print("   two or three letters", rng([x for x in A if x["n"] < 4]))
    print("\nB7 rows, closed half, at a line change")
    for x in H[1][0]:
        if x["hit"]: print(x["r"]["hd_nr"], "|", x["part"], "| jump", x["jump"], "|", x["ctx"])
