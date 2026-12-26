"""Asked for in a review by another Claude session, 27 December 2026. Added check, both halves, second rows put back. Written before running.
python3 -I period_check.py translit.csv PROJECTDIR      (also for the Haft Tappeh file, with its own PROJECTDIR)
Sign shapes changed with time, so one usual width per sign may mix shapes. Each period is fitted by itself: its own sign widths and column scales.
P1 Ur III only, first sign, all lines. Holds if the range is below 0. Fails if the slope is above -0.03. Otherwise can't tell.
P2 Everything else together. No mark, few lines.
P3 Stretching or squeezing: the slope below and above the usual load, all lines and Ur III. No mark.
P4 Lines set aside: mean load and mean first-sign squeeze of those with a true second row and the others. To explain an odd average. No mark.
P5 Which columns, periods, genres and languages the file names. No mark."""
import collections, contextlib, csv, io, os, re, statistics as st, sys
P = os.path.abspath(sys.argv[2]); sys.path.insert(0, P)
csv.field_size_limit(10**9); rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8"), delimiter=";"))
print("P5 columns", list(rows[0]))
for k in rows[0]:
    if re.search("period|genre|lang", k, re.I): print("  ", k, collections.Counter((r[k] or "")[:40] for r in rows).most_common(12))
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "debunk_wrapped.py")).read().split("# Could dropping")[0]
cut = "n = collections.Counter(r[\"charname\"] for v in lines for r in v)"; assert src.count(cut) == 1
def fit(keep):
    s = src.replace(cut, "lines = [v for v in lines if KEEP(v)]\n" + cut)
    g = {"__file__": os.path.join(P, "debunk_wrapped.py"), "__name__": "w", "KEEP": keep}
    with contextlib.redirect_stdout(io.StringIO()): exec(compile(s, "w", "exec"), g)
    return g["X"], g["debunk"].F, g["debunk"].rng
ur = lambda v: (v[0].get("Time_period") or "").startswith("Ur III")
def say(name, X, F, rng):
    print(name, rng(X, F)); lo = [r for r in X if r["F"][0] < 0]; hi = [r for r in X if r["F"][0] > 0]; print("   below the usual load", rng(lo, F)); print("   above the usual load", rng(hi, F))
A = fit(lambda v: True); say("all lines", *A); print("   one row", sum(r["one"] for r in A[0]), "set aside", sum(not r["one"] for r in A[0]))
if any(ur(r["v"]) for r in A[0]):
    say("P1 Ur III only", *fit(ur)); say("P2 the rest", *fit(lambda v: not ur(v)))
brk = lambda v: any(b["x0"] < a["x0"] and (b["y0"]+b["y1"])/2 > a["y1"] for a, b in zip(v, v[1:]))
for nm, Z in (("true second row", [r for r in A[0] if not r["one"] and brk(r["v"])]), ("other set aside", [r for r in A[0] if not r["one"] and not brk(r["v"])])):
    if Z: print("P4", nm, len(Z), "mean load %+.3f, mean first-sign squeeze %+.3f" % (st.mean(r["F"][0] for r in Z), st.mean(r["F"][1] for r in Z)))
