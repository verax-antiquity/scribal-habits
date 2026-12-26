"""Heidelberg inscription texts (Epigraphische Datenbank Heidelberg, CC BY-SA 4.0): shared loader, letter alignment and open/closed split.

curl -O https://edh.ub.uni-heidelberg.de/data/download/edh_data_text.csv     60 MB, last updated 2021
Usage: python3 -I load.py edh_data_text.csv     prints counts, writes rows.csv. Prints no letter pairs from the closed half.

Marks used by the editors in atext:
  <T=I>  the stone has I, the editor reads T       <T>  letter left out by the cutter      {T}  letter cut by mistake
  (..)   abbreviation filled out, not on the stone  [..] lost or restored                  ( ! ) odd spelling, meant
"""
import collections, csv, hashlib, os, re, sys

SHA = "2346db8c1b578ae09c00f29222fe852b420c502bf80265a62d06e7aa2645643f"
csv.field_size_limit(10 ** 8)


def place(r):
    return r["geo_id1"] or r["fo_modern"] or r["fo_antik"] or r["provinz"]


def half(r):
    """0 open, 1 closed. By find spot, so one workshop's stones stay on one side."""
    return int(hashlib.sha256(("stonecut|" + place(r)).encode()).hexdigest(), 16) % 2


def letters(t):
    """The letters on the stone, in order: (line, meant, cut, sure, starts a word). meant '' = cut by mistake, cut '' = left out."""
    out, line, i, lost, surplus, word = [], 0, 0, False, False, True
    t = re.sub(r"\(!\)|\(\?\)|#[^#\s]*#\S*", "", t)
    while i < len(t):
        c = t[i]
        if c == "(":                                       # expansion: not on the stone
            j = t.find(")", i); i = len(t) if j < 0 else j + 1; continue
        if c == "<":
            j = t.find(">", i)
            if j < 0: break
            body = t[i + 1:j]; i = j + 1
            a, _, b = body.partition("=")
            a, b = (re.sub(r"[^A-Za-z]", "", x).upper() for x in (a, b))
            if "=" in body:
                new = [(line, x, y, not lost) for x, y in zip(a, b)] if len(a) == len(b) else [(line, a, b, not lost)]
            else: new = [(line, x, "", not lost) for x in a]
            out += [x + (word and k == 0,) for k, x in enumerate(new)]; word = word and not new
            continue
        if c == "[": lost = True
        elif c == "]": lost = False
        elif c == "{": surplus = True
        elif c == "}": surplus = False
        elif c == "/": line += 1
        elif c.isascii() and c.isalpha():
            u = c.upper(); out.append((line, "" if surplus else u, u, not lost, word)); word = False
        elif c.isspace(): word = True
        i += 1
    return out


def load(path):
    if hashlib.sha256(open(path, "rb").read()).hexdigest() != SHA:
        sys.exit("a different version of the file: check before going on")
    R = [{k: (v or "").strip() for k, v in r.items() if k} for r in csv.DictReader(open(path, encoding="utf-8"))]
    log = [("edh", "all records", len(R), len(R), "")]
    for name, keep in [("has a text", lambda r: r["atext"]),
                       ("at least one sure letter", lambda r: any(x[3] for x in r["L"]))]:
        n = len(R)
        if "sure" in name:
            for r in R: r["L"] = letters(r["atext"])
        R = [r for r in R if keep(r)]; log.append(("edh", name, n, len(R), "no transcribed text" if name == "has a text" else "nothing left on the stone but restorations or symbols"))
    for r in R: r["half"] = half(r)
    return R, log


if __name__ == "__main__":
    R, log = load(sys.argv[1])
    log.append(("edh", "open half", len(R), sum(r["half"] == 0 for r in R), "other half kept closed, split by find spot"))
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rows.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(("file", "step", "rows_in", "rows_out", "reason")); w.writerows(log)
    for l in log: print(l)
    print("find spots", len({place(r) for r in R}), "sure letters", sum(x[3] for r in R for x in r["L"]))
