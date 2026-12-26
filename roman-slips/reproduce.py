"""Rerun every number in "Two kinds of slip in edited Latin inscriptions" and compare it with the saved results, in any order.
python3 reproduce.py edh_data_text.csv        about 4 minutes. Get the file first, see README.md. Exits 1 if anything differs."""
import csv, os, re, subprocess, sys, tempfile
H = os.path.dirname(os.path.abspath(__file__)); F = os.path.abspath(sys.argv[1]); T = tempfile.mkdtemp(); bad = 0
R, W = "repeats", "wrong-letters"
RUNS = [(W, "as-frozen/lookalikes.py", ["closed"], "result-closed.txt"), (W, "lookalikes.py", ["open"], "result-corrected-open.txt"), (W, "lookalikes.py", ["closed"], "result-corrected-closed.txt"), (R, "linebreak.py", ["open"], "result-open.txt"),
        (R, "linebreak.py", ["closed"], "result-closed.txt"), (R, "after_test.py", [], "result-after.txt"), (R, "debunk.py", [], "debunk-result.txt"), (R, "debunk_types.py", [], "debunk-types.txt"),
        (R, "ends_check.py", [os.path.join(H, R)], "ends-check.txt"), (W, "planted.py", [], "planted.txt"), (W, "debunk.py", [], "debunk-result.txt"), (W, "review_check.py", [], "review-check.txt"),
        (W, "review2_check.py", [], "review2-check.txt"), (W, "review3_check.py", [], "review3-check.txt"), (W, "review4_check.py", [], "review4-check.txt"),
        (W, "review5_check.py", [T], "review5-check.txt"), (W, "btext_check.py", [os.path.join(T, "btext-check.csv")], None)]
def lines(t): return sorted(" ".join(sorted(re.split(r"[\s,()\[\]']+", x.strip()))) for x in t.strip().splitlines() if x.strip())   # order aside: ties come out in any order
for d, s, a, saved in RUNS:
    p = subprocess.run([sys.executable, "-I", os.path.join(H, d, s), F] + a, capture_output=True, text=True)
    if saved is None: ok = p.returncode == 0; print(p.stdout.strip())
    else: ok = p.returncode == 0 and lines(p.stdout) == lines(open(os.path.join(H, d, saved), encoding="utf-8").read())
    bad += not ok; print("same     " if ok else "DIFFERENT", d + "/" + s, *[x for x in a if os.sep not in x], flush=True)
    if not ok:
        new, old = lines(p.stdout), lines(open(os.path.join(H, d, saved), encoding="utf-8").read()) if saved else []
        print("   ", p.stderr[-300:]); [print("    now:", x[:180], "\n    was:", y[:180]) for x, y in list(zip(new, old)) if x != y][:3]; print("    lines", len(new), len(old))
for f in ("pairs.csv", "photos.csv", "btext-check.csv"):
    ok = sorted(csv.reader(open(os.path.join(T, f), encoding="utf-8"))) == sorted(csv.reader(open(os.path.join(H, W, f), encoding="utf-8"))); bad += not ok; print("same     " if ok else "DIFFERENT", W + "/" + f)
print("everything matches" if not bad else f"{bad} differ"); sys.exit(bool(bad))
