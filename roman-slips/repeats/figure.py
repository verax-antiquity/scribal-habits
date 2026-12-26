"""Figure 1, from debunk-result.txt and debunk-types.txt. python3 figure.py"""
import os, re, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
h = os.path.dirname(os.path.abspath(__file__)); D = open(os.path.join(h, "debunk-result.txt")).read(); T = open(os.path.join(h, "debunk-types.txt")).read()
P = r" ([\d.]+) \(([\d.]+) to ([\d.]+)\), (\d+) of (\d+)"
def sec(t, k): return t.split("== " + k)[1].split("\n== ")[0]
rows = [("All repeats of 2+ letters", "as frozen R", D), ("  Part of a word, twice inside it\n  CRESCE / {ce}NTI", "  overlap", T), ("  Word begun, then begun again\n  CATILINAE {su} / SUFRAGATUR", "  restart", T), ("  Whole words\n  ET / {et}", "  word", T), ("Wrong letters inside words", "B9 wrong letters inside words", D), ("Wrong letters starting a word", "   wrong letters at the start of a word", D)]
fig, ax = plt.subplots(figsize=(7.2, 4.3), layout="constrained")
for j, (half, c) in enumerate((("open", "#0072B2"), ("closed", "#D55E00"))):
    for i, (lab, k, t) in enumerate(rows):
        v, lo, hi, a, n = re.search(re.escape(k) + P, sec(t, half)).groups(); y = -i + (.14 if j == 0 else -.14)
        ax.plot([float(lo), float(hi)], [y, y], color=c, lw=1.6); ax.plot(float(v), y, "o", color=c, ms=5, label=("Explored half" if j == 0 else "Closed half") if i == 0 else None); ax.text(20.5, y, f"{a} of {n}", fontsize=7, va="center", color=c)
ax.axvline(1, color="#999", lw=1); ax.set_xscale("log"); ax.set_xlim(.45, 20); ax.set_xticks([.5, 1, 2, 5, 10], ["0.5", "1", "2", "5", "10"]); ax.minorticks_off(); ax.set_yticks([-i for i in range(len(rows))], [r[0] for r in rows], fontsize=8)
ax.set_xlabel("Times fair chance of falling at a change of line"); ax.spines[["top", "right"]].set_visible(False); ax.legend(frameon=False, fontsize=8, loc="lower right"); ax.text(20.5, .55, "at a line change", fontsize=7, color="#555")
fig.savefig(os.path.join(h, "fig_slips.png"), dpi=200)
