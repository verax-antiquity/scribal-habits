"""Do wrong letters on Roman stones follow letters that look alike in cursive, or in capitals?
python3 -I lookalikes.py edh_data_text.csv open|closed
Pair lists were fixed from published statements by editors, not from these data:
  CURSIVE: Bath tablets (RIB, tabsulis/handwriting) and Vindolanda I, letter forms (RIB, tabvindol ch4-d), E/S from Mallon 1978 (Scrittura e civilta 2), less any pair also alike in capitals
  CAPITAL: Purnelle, La faute du graveur; Sartori on L'errore in epigrafia; plus pairs sharing a stem and bowl or bars
  SOUND: pairs that swap for reasons of pronunciation or spelling: left out of everything
  NEUTRAL: every other pair
"""
import collections, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from load import load, place

P = lambda s: {frozenset(x) for x in s.split()}
CURSIVE_BATH = P("AR EN")                       # the Bath editor says scribes themselves confused these; BD goes under capitals too, so apart
CURSIVE = P("AR EN PC PT AD AP AC AI CI GH LB UQ ES")        # ES: Mallon 1978, third-century cursive
CAPITAL = P("EF CG OD OC IT IL TL RP OQ MN EL FI FT FP FL HI HN NI BR BD BP PI PD CQ GO GQ TE DI KR UN MA NA HM RK DR BE")
SOUND = P("EI OU BU DT CG CQ CK QK MN BP SX IY UY AE AO EO AU EU IU IO GI PF TS CS GQ HF BM RL DL NL TC")
LET = "ABCDEFGHILMNOPQRSTUX"


def swaps(R):
    """Single wrong letters as (find spot, meant, cut); V counted as U. Pairs merely exchanged (RI for IR) are left out."""
    N, out, gone = collections.Counter(), [], 0
    f = lambda x: x.replace("V", "U")
    for r in R:
        q = [(f(m), f(c)) for l, m, c, s, *_ in r["L"] if s and len(m) == 1 and len(c) == 1]
        N.update(m for m, c in q)
        bad = [i for i, (m, c) in enumerate(q) if m != c]
        ex = {k for i in bad if i + 1 < len(q) and q[i] == q[i + 1][::-1] for k in (i, i + 1)}
        gone += len(ex)
        out += [(place(r),) + q[i] for i in bad if i not in ex and q[i][0] in LET and q[i][1] in LET]
    return N, out, gone


def groups():
    allp = {frozenset((a, b)) for a in LET for b in LET if a < b}
    cur = CURSIVE - CAPITAL - SOUND
    cap = CAPITAL - SOUND
    return {"cursive": cur, "cursive, Bath": CURSIVE_BATH - CAPITAL - SOUND, "capital": cap, "P/T P/C B/L": P("PT PC BL"), "neutral": allp - CURSIVE - CAPITAL - SOUND}


def rates(N, sw, G):
    c = collections.Counter(frozenset(x[1:]) for x in sw)
    return {g: sum(c[p] for p in ps) / sum(N[a] * N[b] for a, b in map(tuple, ps)) for g, ps in G.items()}


def run(R, boots=2000, seed=1):
    G = groups(); N, sw, gone = swaps(R)
    c = collections.Counter(frozenset(x[1:]) for x in sw)
    print(f"{len(R)} inscriptions, {len(sw)} single wrong letters, {gone} set aside as exchanged")
    base = rates(N, sw, G); by = collections.defaultdict(list)
    for s in sw: by[s[0]].append(s)
    keys = sorted(by); rnd = random.Random(seed); B = collections.defaultdict(list)
    for _ in range(boots):
        t = [s for k in rnd.choices(keys, k=len(keys)) for s in by[k]]
        b = rates(N, t, G)
        for g in G: B[g].append(b[g] / b["neutral"] if b["neutral"] else float("inf"))
    for g in G:
        q = sorted(B[g]); print(f"{g}: {len(G[g])} pairs, {sum(c[p] for p in G[g])} slips, {base[g]/base['neutral']:.2f} times neutral ({q[int(.025*boots)]:.2f} to {q[int(.975*boots)]:.2f})")
    return N, c, G


if __name__ == "__main__":
    R, _ = load(sys.argv[1]); h = {"open": 0, "closed": 1}[sys.argv[2]]
    N, c, G = run([r for r in R if r["half"] == h])
    k = sum(c[p] for p in G["neutral"]) / sum(N[a] * N[b] for a, b in map(tuple, G["neutral"]))
    for p in sorted(G["cursive"], key=lambda p: -c[p]): a, b = sorted(p); print("  ", a, b, c[p], "expected", round(k * N[a] * N[b], 1))
