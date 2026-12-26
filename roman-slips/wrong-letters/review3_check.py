"""Third, short review: what the columns of the date table really hold, and capitals against the redrawn list.   python3 -I review3_check.py edh_data_text.csv"""
import contextlib, io, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
with contextlib.redirect_stdout(io.StringIO()): exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "review2_check.py")).read())
P13 = G["cursive"]; print(len(P13), "frozen cursive pairs;", len(CUR), "with Mallon's C/S, A/X, I/S;", len(CUR | X), "with C/E, N/R, R/S as well")
print("capital, unrelated as in the paper", ratio(N, S, CAP, NEU)); print("capital, C/E N/R R/S taken off the unrelated list", ratio(N, S, CAP, NEU - X))
for n, R in (("ending by 250", [r for r in D if num(r.get("dat_jahr_e")) is not None and num(r["dat_jahr_e"]) <= 250]), ("from 250", [r for r in D if (num(r.get("dat_jahr_a")) or -999) >= 250])):
    n2, s2 = sw(R); print(n, "| 13:", ratio(n2, s2, P13, G["neutral"]), "| 16:", ratio(n2, s2, CUR, NEU), "| 19:", ratio(n2, s2, CUR | X, NEU - X))
