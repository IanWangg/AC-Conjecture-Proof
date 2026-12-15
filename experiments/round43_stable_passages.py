#!/usr/bin/env python3
"""Round 43 `stable` (research/round-43-stable.md, section 2): describe the shortest type-changing passages.

For each path file (slot encoding, "stepK_KIND", written by round43_stable_meet.cpp meet --finishlayer), every class on
the path is listed with the move kind that reached it, V and tw; classes with tw <= TWMAX (default 3) also get
|Hom(Gamma, A_5)| and, for every twisted cell c_i, |Hom(Gamma / <<d c_i>>, A_5)| (the count after "removing the cone
point of c_i"; meet43 conecounts, cells listed with their lengths).

Bigon rule (section 2.2).  For an N or N^{-1} step between classes with known counts, let P be the end with fewer
vertices and Q = N_v P the other.  If no cell flips (m = 0, hence tw(Q) = tw(P) + 1), round-36-orbifold Prop. 2.1(a)
gives Gamma(P) = Gamma(Q) / <<y>> for the new twisted bigon y, so |Hom(Gamma(P), A_5)| equals the cone-removal count of
a twisted cell of length 2 of Q.  The script prints "bigon-consistent" when this holds and "m > 0" when it fails (then
some cells flipped).  The summary gives the tw pattern of the passage and the A_5 counts of its tw = 2 classes.

  python3 -B round43_stable_passages.py MEET43 [--twmax T] PATHFILE [PATHFILE ...]
"""
import os
import re
import subprocess
import sys
import tempfile


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, check=True)


def main():
    meet = sys.argv[1]
    args = sys.argv[2:]
    twmax = 3
    if args and args[0] == "--twmax":
        twmax = int(args[1])
        args = args[2:]
    for fn in args:
        r = run([meet, "pathlt", fn])
        lines = r.stdout.splitlines()
        names = r.stderr.splitlines()
        kinds = [n.split("_", 1)[1] for n in names]
        tws = [int(l.split()[0]) for l in lines]
        Vs = [int(l.split()[1]) for l in lines]
        small = [i for i, t in enumerate(tws) if t <= twmax]
        info = {}
        if small:
            # temporary file next to the path file (the caller's scratch directory)
            with tempfile.NamedTemporaryFile("w", suffix=".lt", delete=False,
                                             dir=os.path.dirname(os.path.abspath(fn))) as f:
                for i in small:
                    f.write(lines[i] + "\n")
                tmp = f.name
            out = run([meet, "conecounts", tmp]).stdout.splitlines()
            os.unlink(tmp)
            for i, o in zip(small, out):
                m = re.search(r"A5=(\d+) killcone:(.*)$", o)
                cones = [x.split(":") for x in m.group(2).split()]
                info[i] = (int(m.group(1)), cones, [int(c) for l, c in cones if l == "len2"])
        print("PASSAGE %s: %d moves" % (os.path.basename(fn), len(lines) - 1))
        for i in range(len(lines)):
            a5 = ""
            if i in info:
                a5 = "A5=%d cone-removal %s" % (info[i][0], " ".join("%s:%s" % (l, c) for l, c in info[i][1]))
            print("  %2d %-5s V=%2d tw=%d %s" % (i, kinds[i], Vs[i], tws[i], a5))
        rule = []
        for i in range(1, len(lines)):
            if kinds[i] not in ("N", "Ninv"):
                continue
            q, p = (i, i - 1) if kinds[i] == "N" else (i - 1, i)
            if p in info and q in info:
                a = info[p][0]
                ok = a in info[q][2]
                rule.append("step %d (%s): P = class %d (tw %d, A5 %d), Q = class %d (tw %d, bigon cone-removal %s): %s" % (
                    i, kinds[i], p, tws[p], a, q, tws[q], info[q][2],
                    "bigon-consistent" if ok else "m > 0 (dtw = %d)" % (tws[q] - tws[p])))
        tw2 = [info[i][0] for i in range(len(lines)) if tws[i] == 2 and i in info]
        print("  tw pattern %s; A5 counts of the tw = 2 classes on the path: %s" % ("".join(str(t) for t in tws), tw2))
        for x in rule:
            print("  " + x)


if __name__ == "__main__":
    main()
