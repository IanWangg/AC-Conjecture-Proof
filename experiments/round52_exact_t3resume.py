#!/usr/bin/env python3
"""Round 52, track exact: resumable T_sigma runs (R49's `tile test`) on weak C3 candidate files.

usage:
  round52_exact_t3resume.py rem CAND OUT...    print CERT3 lines of CAND holding only the NEW3 candidates whose verdict
                                               (DROP / KEEP / LIMIT / HANG line) is in none of the OUT files
  round52_exact_t3resume.py merge CAND OUT...  one verdict per candidate (first occurrence), in CAND order, plus a check that
                                               every candidate of CAND has exactly one verdict (duplicates must agree)

The engine `tile test FILE SIGMA` reads CERT3 lines (W = third field, u = field after the first 'u', candidates = NEW3:v tokens)
and prints one verdict line per candidate, flushed, so a segment cut by `timeout` loses at most the candidate in progress.
"""
import os
import sys


def cands(fn):
    for ln in open(fn):
        if not ln.startswith("CERT3"):
            continue
        f = ln.split()
        W = f[2]
        u = f[f.index("u") + 1]
        vs = [t[5:] for t in f if t.startswith("NEW3:")]
        yield W, u, vs


def verdicts(fns):
    d = {}
    for fn in fns:
        if not os.path.exists(fn):
            continue
        for ln in open(fn):
            f = ln.split()
            if len(f) == 7 and f[0] in ("DROP", "KEEP", "LIMIT", "HANG") and f[1] == "W" and f[3] == "u" and f[5] == "v":
                key = (f[2], f[4], f[6])
                if key in d and d[key] != f[0]:
                    sys.exit("conflicting verdicts for %s: %s %s" % (key, d[key], f[0]))
                d[key] = f[0]
    return d


def main():
    mode, cand, outs = sys.argv[1], sys.argv[2], sys.argv[3:]
    d = verdicts(outs)
    if mode == "rem":
        for W, u, vs in cands(cand):
            rest = [v for v in vs if (W, u, v) not in d]
            if rest:
                print("CERT3 W %s u %s %s" % (W, u, " ".join("NEW3:" + v for v in rest)))
    elif mode == "merge":
        tot = miss = 0
        for W, u, vs in cands(cand):
            for v in vs:
                tot += 1
                if (W, u, v) in d:
                    print("%s W %s u %s v %s" % (d[(W, u, v)], W, u, v))
                else:
                    miss += 1
        print("# merge candidates %d with verdict %d missing %d" % (tot, tot - miss, miss))
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
