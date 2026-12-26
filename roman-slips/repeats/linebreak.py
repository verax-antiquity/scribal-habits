"""Do cutters repeat themselves when they change line, and is that true of wrong letters too?
python3 -I linebreak.py edh_data_text.csv open|closed
A repeat: letters the editor marks as cut by mistake, {..}, two or more, that match the letters just before or just after them.
What counts is the JOIN between the two copies: is it a line change? So it doesn't matter which copy the editor bracketed.
A swap: one letter cut for another. It counts as at a line change if it is the first letter of a line.
Chance: how often a join OF THE SAME KIND is a line change. Lines break between words and syllables, and so do repeats, so a plain
share would flatter the result. Kind = new word or not, and vowel or consonant for the letter before, the letter after and the one after that.
Scaled by how many line changes the stone has. "plain" is the unadjusted share, for comparison."""
import collections, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from load import load, place


VOW = set("AEIOUVY")


def kind(cut, k, word=None):
    v = lambda x: x[2] in VOW
    return (cut[k][4] if word is None else word, v(cut[k-1]), v(cut[k]), v(cut[k+1]) if k + 1 < len(cut) else None)


def events(r):
    q = [x for x in r["L"] if x[2] or len(x[1]) == 1]
    cut = [x for x in q if x[2]]                             # what stands on the stone
    out, i = [], 0
    while i < len(cut):
        if cut[i][1] != "" or not cut[i][3]: i += 1; continue
        j = i
        while j + 1 < len(cut) and cut[j+1][1] == "" and cut[j+1][3]: j += 1
        n = j - i + 1; t = "".join(x[2] for x in cut[i:j+1])
        for a, b, joint in ((i - n, i, i), (j + 1, j + 1 + n, j + 1)):
            if a >= 0 and b <= len(cut) and "".join(x[2] for x in cut[a:b]) == t:
                out.append(("repeat 2+" if n > 1 else "repeat 1", cut[joint-1][0] != cut[joint][0], n, kind(cut, joint))); break
        else: out.append(("other extra", cut[i][0] != cut[i-1][0] if i else False, n, kind(cut, i) if i else None))
        i = j + 1
    for k in range(1, len(cut)):
        l, m, c, s = cut[k][:4]
        if s and len(m) == 1 and len(c) == 1 and m != c and {m, c} != {"U", "V"}: out.append(("swap", cut[k-1][0] != l, 1, kind(cut, k)))
    for k in range(1, len(q)):
        if q[k][2] == "" and q[k][3]: out.append(("left out", q[k-1][0] != q[k][0], 1, None))
    joins = max(0, len(cut) - 1); brk = sum(cut[k][0] != cut[k-1][0] for k in range(1, len(cut)))
    return out, joins, brk, [(kind(cut, k), cut[k][0] != cut[k-1][0]) for k in range(1, len(cut))]


def run(R, boots=2000, seed=1, only=None):
    by = collections.defaultdict(lambda: collections.defaultdict(list)); E = [(place(r),) + events(r) for r in R]
    n, b = collections.Counter(), collections.Counter()
    for _, _, J, B, ks in E:
        if B:
            for k, hit in ks: n[k] += 1; b[k] += hit
    rate = {k: b[k] / n[k] for k in n}
    for pl, ev, J, B, ks in E:
        if not B or not ev: continue
        scale = B / sum(rate[k] for k, _ in ks)              # this stone's line changes against what its kinds of join predict
        for k, hit, size, kd in ev:
            if only is None or (kd and kd[0] == only): by[k][pl].append((hit, B / J, min(1, scale * rate[kd]) if kd in rate else B / J))
    for k in ("repeat 2+", "repeat 1", "other extra", "swap"):
        P = by[k]; keys = sorted(P); rnd = random.Random(seed)
        v = [x for p in keys for x in P[p]]; f = lambda v: sum(x[0] for x in v) / sum(x[2] for x in v)
        b = sorted(f([x for p in rnd.choices(keys, k=len(keys)) for x in P[p]]) for _ in range(boots))
        print(f"{k}: {len(v)} slips, {len(keys)} find spots, {sum(x[0] for x in v)} at a line change, plain chance {sum(x[1] for x in v):.1f}, fair chance {sum(x[2] for x in v):.1f}, ratio to fair {f(v):.2f} ({b[int(.025*boots)]:.2f} to {b[int(.975*boots)]:.2f})")


if __name__ == "__main__":
    R, _ = load(sys.argv[1]); h = {"open": 0, "closed": 1}[sys.argv[2]]
    if len(sys.argv) > 3:                                     # count only, no positions
        c = collections.Counter(k for r in R if r["half"] == h for k, *_ in events(r)[0]); print(dict(c)); sys.exit()
    H = [r for r in R if r["half"] == h]
    run(H)
    print("-- inside words only"); run([dict(r, L=r["L"]) for r in H], only=False)
