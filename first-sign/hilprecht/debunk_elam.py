"""debunk.py and debunk_wrapped.py, unchanged, on Haft Tappeh. python3 -I debunk_elam.py ht.csv"""
import importlib.util, os, runpy, sys
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
s = importlib.util.spec_from_file_location("load", os.path.join(here, "..", "haft-tappeh", "load.py")); m = importlib.util.module_from_spec(s); sys.modules["load"] = m; s.loader.exec_module(m)
m.tablet = lambda r: r["ID"].rsplit("_", 1)[0].strip(); m.half = lambda t: 1; m.box = lambda b: (b[0], b[0]+b[2], b[1], b[1]+b[3])
runpy.run_path(os.path.join(here, "debunk.py"), run_name="__main__"); print("\n== second row"); runpy.run_path(os.path.join(here, "debunk_wrapped.py"), run_name="__main__")
