"""Do the 213 repeats stand twice in the database's other column, btext (letters as on the stone)? 26 December 2026, after the author compared four by eye.
python3 -I btext_check.py edh_data_text.csv OUT.csv   Same editors, so this checks our reading of the marks, not the stone."""
import csv, os, re, sys, collections
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "..", "repeats"))
import debunk as L
from load import load
D, _ = load(sys.argv[1]); c = collections.Counter(); out = []
for r in D:
    cut = [x for x in r["L"] if x[2]]
    if not any(cut[k][0] != cut[k-1][0] for k in range(1, len(cut))): continue
    for k, m, t in L.repeats(cut):
        b = re.sub(r"[^A-Z/]", "", r["btext"].upper().replace("U", "V")); t = t.replace("U", "V"); line = cut[k][0] != cut[k-1][0]
        x = "/*".join(t); same = re.search(x + x, b); brk = re.search(x + "/+" + x, b)
        res = "no btext" if not b else "agrees" if (brk if line else same and not brk) else "twice, but line change differs" if (same or brk or re.search(x + "/*" + x, b)) else "not found twice"
        c[(line, res)] += 1; out.append((r["hd_nr"], int(line), t, res, L.show(cut, k, m), r["btext"]))
csv.writer(open(sys.argv[2], "w", newline="")).writerows([("hd_nr", "at_line_change", "letters", "result", "ours", "btext")] + out)
for q, n in sorted(c.items()): print("at a line change" if q[0] else "elsewhere", "|", q[1], n)
