"""Second review, checks chosen before running, over ALL lines (second rows put back). python3 -I review2_check.py translit.csv PROJECTDIR
a closed half alone, open half alone   b first sign not a number   c first sign a number   d the lines the test set aside, against the rest"""
import sys, io, contextlib, os, random
P = os.path.abspath(sys.argv[2]); sys.path.insert(0, P)
with contextlib.redirect_stdout(io.StringIO()):
    src = open(os.path.join(P, "debunk_wrapped.py")).read().split("# Could dropping")[0]
    g = {"__file__": os.path.join(P, "debunk_wrapped.py"), "__name__": "w"}; exec(compile(src, "w", "exec"), g)
X, F, rng = g["X"], g["debunk"].F, g["debunk"].rng
import re
def num(r): return bool(re.search(r"\((\d+/?\d*U?|SZ|\d+[A-Z]*.*|SZ\..*)\)", r["n"][0])) or bool(re.match(r"(one|two|three|four|five|six|seven|eight|nine|DISZ|ASZ|MIN|ESZ|LIMMU|IA2|U_|U$)", r["n"][0]))
import collections
print("counted as numbers:", collections.Counter(r["n"][0] for r in X if num(r)).most_common(30))
print("most common of the others:", collections.Counter(r["n"][0] for r in X if not num(r)).most_common(15))
print("all", rng(X, F))
for h in (0, 1): print("half", h, rng([r for r in X if r["v"][0]["half"] == h], F))
print("not a number", rng([r for r in X if not num(r)], F)); print("a number", rng([r for r in X if num(r)], F))
# d: difference in slope, set-aside minus one-row, redrawing tablets
T = collections.defaultdict(list)
for r in X: T[r["t"]].append(r)
rd = random.Random(2); k = sorted(T); D = []
for _ in range(1000):
    z = [r for t in rd.choices(k, k=len(k)) for r in T[t]]; D.append(F([r for r in z if not r["one"]]) - F([r for r in z if r["one"]]))
D.sort(); print("set aside minus one-row %+.3f (%+.3f to %+.3f)" % (F([r for r in X if not r["one"]]) - F([r for r in X if r["one"]]), D[25], D[974]))
