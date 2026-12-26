"""Checks asked for by two outside AI reviews, 26 December 2026. python3 -I review5_check.py edh_data_text.csv OUTDIR
Both halves, so none of this is a fresh test. Marks written before running:
S1 Repeats against joins with the SAME TWO LETTERS either side (and new word or not), scaled to the stone. Holds if at least 1.5 and bottom of range above 1.
S2 The same inside words. Holds if bottom of range above 1.5.
S3 Repeats against other joins of the same kind on the SAME STONE, the repeat's own join left out. Holds as S1.
S4 Wrong letters, redrawing letter pairs as well as find spots, so a few odd pairs can't carry it. Capital holds if bottom above 5; cursive (16 pairs) if top below 2.
S5 Expected share of capital pairs if any letter were swapped for any other by how common both are. No mark.
S6 How many slips have a photograph. No mark. Writes pairs.csv (all 190 pairs) and photos.csv."""
import collections, csv, os, random, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); sys.path.insert(1, os.path.join(H, "..", "repeats"))
import lookalikes as K, importlib.util
from load import load, place
sp = importlib.util.spec_from_file_location("lob", os.path.join(H, "..", "repeats", "debunk.py")); L = importlib.util.module_from_spec(sp); sp.loader.exec_module(L)
D, _ = load(sys.argv[1]); out = sys.argv[2]
def ci(F, keys, n=2000, seed=1):
    rd = random.Random(seed); o = sorted(F(rd.choices(keys, k=len(keys)), rd) for _ in range(n)); return o[int(.025*n)], o[int(.975*n)]
# repeats
kd = lambda c, k: (c[k][4], c[k-1][2], c[k][2]); n, b, S = collections.Counter(), collections.Counter(), []
for r in D:
    c = [x for x in r["L"] if x[2]]; br = [None] + [c[k][0] != c[k-1][0] for k in range(1, len(c))]
    if not any(br[1:]): continue
    for k in range(1, len(c)): q = kd(c, k); n[q] += 1; b[q] += br[k]
    rep = list(L.repeats(c))
    if rep: S.append((r, c, br, rep))
E = []; same = []
for r, c, br, rep in S:
    sc = sum(br[1:]) / sum(b[kd(c, k)] / n[kd(c, k)] for k in range(1, len(c)))
    for k, m, t in rep:
        q = kd(c, k); E.append((place(r), br[k], min(1, sc * b[q] / n[q]), c[k][4], r, m, t, L.show(c, k, m), L.K.kind(c, k)))
        o = [br[j] for j in range(1, len(c)) if j != k and L.K.kind(c, j) == L.K.kind(c, k)]
        if o: same.append((place(r), br[k], sum(o) / len(o)))
def rat(v):
    by = collections.defaultdict(list); [by[x[0]].append(x) for x in v]; f = lambda w: sum(x[1] for x in w) / max(1e-9, sum(x[2] for x in w))
    return "%.2f (%.2f to %.2f), %d of %d, expected %.1f" % (f(v), *ci(lambda ks, rd: f([x for k in ks for x in by[k]]), sorted(by)), sum(x[1] for x in v), len(v), sum(x[2] for x in v))
print("S1", rat(E)); print("S2", rat([x for x in E if not x[3]])); print("S3", rat(same))
# wrong letters
G = K.groups(); M = K.P("CS AX IS"); C, U, CAP = G["cursive"] | M, G["neutral"] - M, G["capital"]; N, sw, gone = K.swaps(D); by = collections.defaultdict(collections.Counter)
for p, x, y in sw: by[p][frozenset((x, y))] += 1
ex = lambda q: N[min(q)] * N[max(q)]; tot = collections.Counter(); [tot.update(v) for v in by.values()]
def fig(A):
    A, UU = sorted(A, key=sorted), sorted(U, key=sorted); f = lambda t, a, u: (sum(t[q] for q in a) / sum(map(ex, a))) / max(1e-30, sum(t[q] for q in u) / sum(map(ex, u)))
    def one(ks, rd):
        t = collections.Counter()
        for k in ks: t.update(by[k])
        return f(t, rd.choices(A, k=len(A)), rd.choices(UU, k=len(UU)))
    return "%.2f (%.2f to %.2f)" % (f(tot, A, UU), *ci(one, sorted(by), 1000))
print("S4 capital", fig(CAP), "| cursive, 16", fig(C), "| cursive, 13", fig(G["cursive"]))
allp = {frozenset((a, c)) for a in K.LET for c in K.LET if a < c}; T = sum(map(ex, allp)); NS = allp - K.SOUND
kind = lambda q: "sound or spelling" if q in K.SOUND else "capital" if q in CAP else "cursive (Mallon, moved later)" if q in M else "cursive" if q in C else "unrelated"
print("S5 slips", sum(tot.values())); 
for g in ("capital", "cursive", "cursive (Mallon, moved later)", "unrelated", "sound or spelling"): Q = [q for q in allp if kind(q) == g]; print("  ", g, len(Q), "pairs,", sum(tot[q] for q in Q), "slips, %.1f%% of all; %.1f%% expected by letter frequency" % (100*sum(tot[q] for q in Q)/sum(tot.values()), 100*sum(map(ex, Q))/T))
k = sum(tot[q] for q in U) / sum(map(ex, U))
with open(os.path.join(out, "pairs.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow("pair list slips expected_at_unrelated_rate expected_by_letter_frequency_alone".split()); [w.writerow(("/".join(sorted(q)), kind(q), tot[q], round(k*ex(q), 1), round(sum(tot.values())*ex(q)/T, 1))) for q in sorted(allp, key=lambda q: (kind(q), -tot[q]))]
ph = [x for x in E if x[4]["foto_nr"] or x[4]["foto_extern"]]; print("S6 repeats with a photo", len(ph), "of", len(E), "; at a line change", sum(x[1] for x in ph)); print("   all records with a photo", sum(bool(r["foto_nr"] or r["foto_extern"]) for r in D), "of", len(D))
with open(os.path.join(out, "photos.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow("hd_nr half at_line_change letters text foto_nr foto_extern".split()); [w.writerow((x[4]["hd_nr"], x[4]["half"], int(x[1]), x[6], x[7], x[4]["foto_nr"], x[4]["foto_extern"])) for x in ph]
