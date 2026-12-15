#!/usr/bin/env python3
"""Round 43 `stable` (research/round-43-stable.md): independent replay of move paths written by round43_stable_meet.cpp
(meet and passage modes) and by capbfs/reach.

Every step of a path file (slot encoding, "stepK_KIND") is confirmed in both directions with Round 25/32's Python move
code and canonical form (round41_stable_q1check.check_path, as round33_stable_pathverify.py does it): forward moves with
all slot orderings, inverse moves by pattern matching; every polyhedron on the way is validated and has chi = 1 and
H_* = 0 (Round 27's SP).  The C++ engine is not used.

  python3 -B round43_stable_pathcheck.py PATHFILE [PATHFILE ...] [--start CODE] [--end CODE] [--negctl]
    prints, per file: OK/REJECTED, the number of moves, the kinds, and (tw, V) of the first and last polyhedron;
    --start/--end (codes with spaces replaced by commas) are compared with the first/last polyhedron's canonical code.
    --negctl drops the last step of every path, so that a supplied --end must be rejected.
  python3 -B round43_stable_pathcheck.py --sets SETA SETB PATHFILE ...
    (lt files "tw V code"): additionally the first polyhedron's canonical code (computed here) must be in SETA and the
    last one's in SETB (the two type sets of a passage, section 2); a path failing this is REJECTED.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round41_stable_q1check import check_path, code_of  # noqa: E402
from round33_stable_pathverify import read_path  # noqa: E402


def main():
    args = sys.argv[1:]
    neg = "--negctl" in args
    start = end = None
    sets = None
    files = []
    i = 0
    while i < len(args):
        a = args[i]
        if a == "--start":
            start = args[i + 1].replace(",", " ")
            i += 2
        elif a == "--end":
            end = args[i + 1].replace(",", " ")
            i += 2
        elif a == "--negctl":
            i += 1
        elif a == "--sets":
            sets = [set(" ".join(l.split()[2:]) for l in open(args[i + k]) if l.strip()) for k in (1, 2)]
            i += 3
        else:
            files.append(a)
            i += 1
    nok = 0
    for fn in files:
        steps = read_path(fn)
        P0, P1 = steps[0][1], steps[-1][1]
        s = start if start is not None else code_of(P0)
        e = end if end is not None else code_of(steps[-2][1] if neg and len(steps) > 1 else P1)
        if neg and end is None:
            e = code_of(P1)  # the dropped last step makes the original end code fail
        ok, msg = check_path(fn, s, e, neg)
        if sets is not None and ok:
            cs, ce = code_of(P0), code_of(P1)
            if cs not in sets[0] or ce not in sets[1]:
                ok, msg = False, msg + "; end classes not in the given sets (start %s, end %s)" % (
                    cs in sets[0], ce in sets[1])
            else:
                msg += "; start in SETA, end in SETB"
        tw0, tw1 = sum(P0.twisted()), sum(P1.twisted())
        print("%s %s: %s; start (tw %d, V %d), end (tw %d, V %d)" % (
            "OK" if ok else "REJECTED", os.path.basename(fn), msg, tw0, P0.V if hasattr(P0, "V") else -1, tw1,
            P1.V if hasattr(P1, "V") else -1))
        nok += ok
    print("%d of %d path files accepted%s" % (nok, len(files), " (NEGATIVE CONTROL)" if neg else ""))


if __name__ == "__main__":
    main()
