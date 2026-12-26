"""Rerun every number in the paper on the first sign of a cuneiform line and compare it with the saved results.
python3 reproduce.py        under a minute on four cores. The data are in data/. Exits 1 if anything differs."""
import concurrent.futures, csv, lzma, os, shutil, subprocess, sys, tempfile
H = os.path.dirname(os.path.abspath(__file__)); T = tempfile.mkdtemp(); A, B = os.path.join(H, "hilprecht"), os.path.join(H, "haft-tappeh")
def unpack(n):
    p = os.path.join(T, n); open(p, "wb").write(lzma.open(os.path.join(H, "data", n + ".xz")).read()); return p
J, E = unpack("hilprecht-12790.csv"), unpack("haft-tappeh-24969.csv")        # load.py checks their checksums
RUNS = [(A, "debunk.py", [J], "debunk-result.txt"), (A, "debunk_elam.py", [E], "debunk-elam.txt"), (A, "debunk_wrapped.py", [J], "debunk-wrapped.txt"), (A, "planning.py", [J, "open"], "result-open.txt"),
        (A, "planning.py", [J, "closed"], "result-closed.txt"), (B, "planning.py", [E, "closed"], "result-closed.txt"), (A, "period_check.py", [J, A], "period-check.txt"),
        (A, "review2_check.py", [J, A], "review2-check.txt"), (A, "use.py", [J], "use-result.txt"), (A, "edge_check.py", [J, A], 0), (A, "edge_check.py", [E, A, "elam"], 1)]
def run(r):
    d, s, a, saved = r; p = subprocess.run([sys.executable, "-I", os.path.join(d, s)] + a, capture_output=True, text=True)
    if isinstance(saved, int): old = open(os.path.join(d, "edge-check.txt"), encoding="utf-8").read().split("HAFT TAPPEH")[saved]     # both sites are saved in one file
    else: old = open(os.path.join(d, saved), encoding="utf-8").read()
    return p.returncode == 0 and p.stdout.strip() == old.strip(), p, old
bad = 0
with concurrent.futures.ThreadPoolExecutor(os.cpu_count()) as X:
    for r, (ok, p, old) in zip(RUNS, X.map(run, RUNS)):
        bad += not ok; print("same     " if ok else "DIFFERENT", os.path.basename(r[0]) + "/" + r[1], *[a for a in r[2] if os.sep not in a], flush=True)
        if not ok: print("   ", p.stderr[-300:]); [print("    now:", x[:180], "\n    was:", y[:180]) for x, y in list(zip(p.stdout.splitlines(), old.splitlines())) if x != y][:3]
for d, f in ((A, J), (B, E)):                                                # load.py writes rows.csv next to itself, so run a copy
    c = os.path.join(T, os.path.basename(d)); os.mkdir(c); [shutil.copy(os.path.join(d, n), c) for n in ("load.py", "planning.py")]
    p = subprocess.run([sys.executable, "-I", os.path.join(c, "load.py"), f], capture_output=True, text=True)
    n = "import sys; sys.path.insert(0, sys.argv[1]); import planning; print(sum(len(v) for h in (0, 1) for v in planning.lines(sys.argv[2], h)))"
    last = subprocess.run([sys.executable, "-c", n, c, f], capture_output=True, text=True).stdout.strip()
    old = [r[1:4] for r in csv.reader(open(os.path.join(d, "rows.csv")))]; new = [r[1:4] for r in csv.reader(open(os.path.join(c, "rows.csv")))] if p.returncode == 0 else []
    ok = len(new) >= 5 and new[:5] == old[:5] and old[5][2] == last          # the last step is counted from planning.py
    bad += not ok; print("same     " if ok else "DIFFERENT", os.path.basename(d) + "/rows.csv")
print("everything matches" if not bad else f"{bad} differ"); sys.exit(bool(bad))
