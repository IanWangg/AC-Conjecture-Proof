#!/usr/bin/env python3
"""Round 36, track torus: summarise exact-torus closure runs of experiments/round36_torus_open.cpp.

Usage: python3 round36_torus_summarize.py RUNDIR TAG [TAG ...]
  For each TAG it reads RUNDIR/run_TAG.txt (program output) and RUNDIR/sig_TAG.txt (--sig file)
  and prints
   * the bounds, the closure status and the counters (nodes, classes, max depth, torus families,
     T(2,.) end states, HUBOPEN, FAMOPEN, time),
   * every exact torus family (key, start state, number of words),
   * the table of T(2,.) end states by (torus word, reflection matrix) taken from the E lines of the
     signature file (every distinct end state is one E line), and the number of such states whose
     reflection the program found outside D (must be 0 for a closed closure).
  A run counts as CLOSED when its output is complete (signature line present) and it reports no
  budget hit, no unprocessed node, no reflection outside D, no frame or torus-key coincidence outside
  D, and no ESCAPE/HUBESC/FAMESC/COINCIDENCE line.  HUBOPEN and FAMOPEN cases are listed separately:
  they are cross-family pairs not decided by the program (see research/round-36-torus.md section 4).
"""
import re
import sys
from collections import Counter


def parse_run(path):
    d = {"complete": False, "tfam": [], "alarms": []}
    try:
        lines = open(path).read().splitlines()
    except OSError:
        d["missing"] = True
        return d
    for ln in lines:
        m = re.match(r"# round36_torus_open exacttorus=(\d) wl<=(\d+) bwl<=(\d+) L=(\d+)", ln)
        if m:
            d["exact"], d["wl"], d["bwl"], d["L"] = map(int, m.groups())
        m = re.match(r"# nodes (\d+) \(by depth: ([^;]*); by kind: ([^)]*)\), classes (\d+), frozen-family searches (\d+) \(hit budget: (\d+)", ln)
        if m:
            d["nodes"] = int(m.group(1))
            depths = [int(t.split(":")[0]) for t in m.group(2).split()]
            d["maxdepth"] = max(depths) if depths else 0
            d["kinds"] = m.group(3)
            d["classes"] = int(m.group(4))
            d["searches"] = int(m.group(5))
            d["budgethit"] = int(m.group(6))
        m = re.match(r"# exact torus family (\d+): key (\S+), start \((\S+), (\S+)\), frame (\S+) \(D-coset (\S+)\), depth (\d+), words (\d+)", ln)
        if m:
            d["tfam"].append({"key": m.group(2), "W": m.group(3), "s": m.group(4), "depth": int(m.group(7)), "words": int(m.group(8))})
        m = re.match(r"# T\(2,P\) end states: reflection in D (\d+), OUTSIDE D (\d+); T\(m,n\) \(m,n>=3\) end states (\d+); frame coincidences outside D (\d+);.*time ([0-9.]+)s", ln)
        if m:
            d["refl_in"], d["refl_out"], d["tmn"], d["coinc"] = map(int, m.groups()[:4])
            d["time"] = float(m.group(5))
        m = re.match(r"# signature: .*distinct T\(2,\.\) end states (\d+), nodes not processed \(depth/maxnodes\) (\d+)", ln)
        if m:
            d["complete"] = True
            d["t2distinct"], d["unprocessed"] = int(m.group(1)), int(m.group(2))
        m = re.match(r"# hub classes met (\d+); hub nodes (\d+); .*undecided \(HUBOPEN\) (\d+)", ln)
        if m:
            d["hubopen"] = int(m.group(3))
        m = re.match(r"# family test \(cap (\d+), budget (\d+)\): .*with g outside D (\d+): connected \(FAMESC\) (\d+), not connected \(FAMOPEN\) (\d+), skipped by --famtestmax (\d+)", ln)
        if m:
            d["ftcap"], d["ftbudget"], d["ftout"], d["famesc"], d["famopen"], d["ftskipped"] = map(int, m.groups())
        m = re.match(r"# exact torus families \(Round 36\): enumerated (\d+) .*words (\d+), .*torus-key coincidences outside D (\d+)", ln)
        if m:
            d["tenum"], d["twords"], d["tcoinc"] = map(int, m.groups())
        if re.match(r"^(ESCAPE|HUBESC|FAMESC|COINCIDENCE)", ln):
            d["alarms"].append(ln[:300])
    d["closed"] = (d["complete"] and d.get("budgethit", 1) == 0 and d.get("unprocessed", 1) == 0
                   and d.get("refl_out", 1) == 0 and d.get("coinc", 1) == 0 and d.get("tcoinc", 0) == 0
                   and d.get("famesc", 0) == 0 and not d["alarms"])
    return d


def parse_sig(path):
    c = Counter()
    n = 0
    try:
        for ln in open(path):
            if ln.startswith("E "):
                parts = ln.split()
                c[(parts[2], parts[3])] += 1
                n += 1
    except OSError:
        return None, 0
    return c, n


def main():
    rundir = sys.argv[1]
    tags = sys.argv[2:]
    rows = []
    for tag in tags:
        d = parse_run(f"{rundir}/run_{tag}.txt")
        sig, ne = parse_sig(f"{rundir}/sig_{tag}.txt")
        rows.append((tag, d))
        print(f"=== {tag}")
        if d.get("missing"):
            print("  (no output)")
            continue
        status = "CLOSED" if d["closed"] else ("INCOMPLETE (timeout or abort)" if not d["complete"] else "NOT CLOSED")
        print(f"  bounds wl {d.get('wl')} bwl {d.get('bwl')} L {d.get('L')} exact {d.get('exact')}: {status}")
        print(f"  nodes {d.get('nodes')} classes {d.get('classes')} max depth {d.get('maxdepth')} kinds {d.get('kinds')} "
              f"family searches {d.get('searches')} budget hits {d.get('budgethit')} unprocessed {d.get('unprocessed')}")
        print(f"  T(2,.) end states: in D {d.get('refl_in')} outside D {d.get('refl_out')}; distinct {d.get('t2distinct')}; "
              f"T(m,n) {d.get('tmn')}; frame coincidences outside D {d.get('coinc')}; torus-key coincidences outside D {d.get('tcoinc')}")
        print(f"  HUBOPEN {d.get('hubopen')}; family test cap {d.get('ftcap')}: g outside D {d.get('ftout')}, FAMESC {d.get('famesc')}, "
              f"FAMOPEN {d.get('famopen')}, skipped {d.get('ftskipped')}; time {d.get('time')} s")
        for t in d["tfam"]:
            print(f"  torus family key {t['key']} start ({t['W']}, {t['s']}) depth {t['depth']} words {t['words']}")
        for a in d["alarms"]:
            print(f"  ALARM {a}")
        if sig is not None:
            print(f"  E lines (distinct T(2,.) end states) {ne}; by (torus word, reflection R_U):")
            for (tw, mat), k in sorted(sig.items(), key=lambda kv: -kv[1]):
                print(f"    {tw:8s} {mat:14s} {k}")
    print()
    print("=== growth table: tag | bwl | L | status | nodes | classes | maxdepth | torus words | T2 end states (distinct) | HUBOPEN | FAMOPEN | time s")
    for tag, d in rows:
        if d.get("missing"):
            continue
        st = "closed" if d["closed"] else ("incomplete" if not d["complete"] else "open")
        print(f"{tag} | {d.get('bwl')} | {d.get('L')} | {st} | {d.get('nodes')} | {d.get('classes')} | {d.get('maxdepth')} | "
              f"{d.get('twords')} | {d.get('t2distinct')} | {d.get('hubopen')} | {d.get('famopen')} | {d.get('time')}")


if __name__ == "__main__":
    main()
