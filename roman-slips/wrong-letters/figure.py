"""Figure 1, from debunk-result.txt. python3 figure.py"""
import os, re, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
h = os.path.dirname(os.path.abspath(__file__)); D = open(os.path.join(h, "debunk-result.txt")).read(); num = r" ([\d.]+) \(([\d.]+) to ([\d.]+)\), (\d+) slips"
sec = lambda k: D.split("== " + k)[1].split("\n\n")[0]
rows = [("Alike in capitals\n(E/F, C/G, I/T ...)", "| capital"), ("Alike in cursive, 13 pairs as tested\n(A/R, E/N, E/S ...)", "E1 cursive"), ("The same with C/S, A/X, I/S", "E2 with C/S A/X I/S"), ("Of the 13: P/T, P/C, B/L", "| three pairs"), ("Both letters have an upright,\non no list", r"E3 other upright pairs \(32\)")]
fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 3.9), layout="constrained", width_ratios=(1.25, 1)); col = {"open": "#0072B2", "closed": "#D55E00"}
for d, (k, name) in enumerate((("open", "Explored half"), ("closed", "Closed half"))):
    for i, (lab, key) in enumerate(rows):
        pat = key if key.startswith("E3") else re.escape(key); v, lo, hi, n = re.search(pat + num, sec(k)).groups(); y = -i + (.14 if d == 0 else -.14)
        a.plot([float(lo), float(hi)], [y, y], color=col[k], lw=1.6); a.plot(float(v), y, "o", ms=5, color=col[k], label=name if i == 0 else None); a.text(24, y, n, fontsize=7, va="center", color=col[k])
a.axvline(1, color="#999", lw=1); a.set_xscale("log"); a.set_xlim(.5, 23); a.set_xticks([.5, 1, 2, 5, 10, 20], ["0.5", "1", "2", "5", "10", "20"]); a.minorticks_off(); a.set_yticks([-i for i in range(len(rows))], [r[0] for r in rows], fontsize=8); a.text(24, .55, "slips", fontsize=7, color="#555")
a.set_xlabel("Times the rate for unrelated letters"); a.legend(frameon=False, fontsize=8, loc="lower right"); a.set_title("a  Groups of letters", loc="left", fontsize=10)
p = [(x, int(n), float(e)) for x, n, e in re.findall(r"([A-Z]{2}) (\d+)/([\d.]+)", D.split("neutral rate): ")[1].split("\n")[0]) if float(e) > 1 and x != "EU"]; p.sort(key=lambda t: t[1]/t[2])
for i, (x, n, e) in enumerate(p): b.plot([e, n], [i, i], color="#ccc", lw=1.5, zorder=0); b.plot(e, i, "o", ms=5, mfc="white", color="#666", label="Expected if unrelated" if i == 0 else None); b.plot(n, i, "o", ms=5, color="#009E73", label="Found" if i == 0 else None)
b.set_yticks(range(len(p)), [x[0]+"/"+x[1] for x, *_ in p], fontsize=8); b.set_xlabel("Wrong letters, both halves"); b.legend(frameon=False, fontsize=8, loc="lower right"); b.set_title("b  Cursive pairs one by one", loc="left", fontsize=10)
for q in (a, b): q.spines[["top", "right"]].set_visible(False)
fig.savefig(os.path.join(h, "fig_pairs.png"), dpi=200)
