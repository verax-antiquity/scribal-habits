"""After the test, not part of it: the same count with each join judged by the letter MEANT, not the letter cut.
python3 -I after_test.py edh_data_text.csv"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import linebreak as K
from load import load
def kind(cut, k, word=None):
    v = lambda x: (x[1] or x[2])[0] in K.VOW
    return (cut[k][4], v(cut[k-1]), v(cut[k]), v(cut[k+1]) if k + 1 < len(cut) else None)
K.kind = kind
R, _ = load(sys.argv[1])
for h in (0, 1):
    print("== half", h); H = [r for r in R if r["half"] == h]; K.run(H, 1000); print("-- inside words"); K.run(H, 1000, only=False)
