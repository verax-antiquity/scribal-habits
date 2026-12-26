"""Figure 1. python3 figure.py translit.csv ht.csv   (reads debunk-*.txt for the right panel)"""
import os, re, subprocess, sys, json
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, numpy as np
h = os.path.dirname(os.path.abspath(__file__)); up = h
code = """
import sys, json, io, contextlib, runpy, os
sys.path.insert(0, %r)
with contextlib.redirect_stdout(io.StringIO()):
    if %d:
        import importlib.util as u
        s = u.spec_from_file_location('load', os.path.join(%r, '..', 'haft-tappeh', 'load.py')); m = u.module_from_spec(s); sys.modules['load'] = m; s.loader.exec_module(m)
        m.tablet = lambda r: r['ID'].rsplit('_', 1)[0].strip(); m.half = lambda t: 1; m.box = lambda b: (b[0], b[0]+b[2], b[1], b[1]+b[3])
    g = runpy.run_path(os.path.join(%r, 'debunk_wrapped.py'), run_name='__main__')
print(json.dumps([r['F'] for r in g['X']]))
"""
D = [json.loads(subprocess.run([sys.executable, "-c", code % (up, e, up, up), f], capture_output=True, text=True, check=True).stdout) for e, f in ((0, sys.argv[1]), (1, sys.argv[2]))]
fig, (a, b) = plt.subplots(1, 2, figsize=(9, 4.2), layout="constrained", width_ratios=(1, 1.15)); col = ("#0072B2", "#D55E00"); name = ("Hilprecht collection", "Haft Tappeh")
for X, c, n, k in zip(D, col, name, (10, 5)):
    X = np.array(X); X = X[np.argsort(X[:, 0], kind="stable")]; parts = np.array_split(X, k); x = [2**(p[:, 0].mean()/np.log(2)) for p in parts]; y = [100*(np.exp(p[:, 1].mean())-1) for p in parts]; e = [100*p[:, 1].std()/len(p)**.5*1.96 for p in parts]
    a.errorbar(x, y, e, fmt="o", ms=5, lw=1, color=c, label=f"{n} ({len(X):,} lines)")
a.axhline(0, color="#999", lw=.8); a.set_xscale("log"); a.set_xticks([.5, .7, 1, 1.4, 2], ["0.5", "0.7", "1", "1.4", "2"]); a.minorticks_off()
a.set_xlabel("Room the rest of the line needs (1 = usual for the column)"); a.set_ylabel("First sign wider or narrower than usual (%)"); a.set_ylim(-11, 11); a.legend(frameon=False, fontsize=8, loc="upper right", bbox_to_anchor=(1, 1.02)); a.set_title("a  All lines, in groups of equal size", loc="left", fontsize=10)
T = [open(os.path.join(up, f)).read() for f in ("debunk-result.txt", "debunk-elam.txt")]; T[0] = T[0].split("== both")[1]; T[1] = T[1].split("== both")[1]; W = [open(os.path.join(up, "debunk-wrapped.txt")).read(), T[1]]
rows = [("One-row lines, as tested", "as frozen F", T), ("All lines", "all, F", W), ("Only fuller lines (one-row)", "C1 above median F", T), ("Same first two signs", "C2 same first two signs F", T), ("Neighbouring lines allowed for", "C4 minus neighbours' squeeze F", T), ("Distance to the second sign", "C5 distance to the second sign F", T)]
for i, (lab, key, src) in enumerate(rows):
    for s in (0, 1):
        m = re.search(re.escape(key) + r" ([+-][\d.]+) \(([+-][\d.]+) to ([+-][\d.]+)\)", src[s]); v, lo, hi = map(float, m.groups()); yy = -i + (.13 if s == 0 else -.13); b.plot([lo, hi], [yy, yy], color=col[s], lw=1.5); b.plot(v, yy, "o", color=col[s], ms=5)
b.axvline(0, color="#999", lw=.8); b.set_yticks([-i for i in range(len(rows))], [r[0] for r in rows], fontsize=8); b.set_xlabel("Slope for the first sign (0 = not squeezed)"); b.set_title("b  The same slope, tested in several ways", loc="left", fontsize=10)
for q in (a, b): q.spines[["top", "right"]].set_visible(False)
fig.savefig(os.path.join(h, "..", "..", "papers", "fig_first_sign.png"), dpi=200)
