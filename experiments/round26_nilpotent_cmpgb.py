#!/usr/bin/env python3
"""Round 26 nilpotent: are two stored Groebner bases (possibly for different monomial orders, e.g.
first implementation + dp and second implementation + Dp) bases of the same ideal?  Each basis is
reduced modulo the other inside the other's own ring (where that other basis is a Groebner basis).

  python3 -B round26_nilpotent_cmpgb.py <compA.sing> <gbA.txt> <compB.sing> <gbB.txt>
"""
import os
import resource
import subprocess
import sys


def limits():
    resource.setrlimit(resource.RLIMIT_AS, (2900000 * 1024, 2900000 * 1024))
    os.nice(10)


def check(comp_own, gb_own, gb_other):
    sc = ['< "%s";' % os.path.abspath(comp_own),
          'ideal G0 = %s;' % open(gb_own).read().strip().rstrip(';'),
          'ideal G = std(G0);',
          'ideal H = %s;' % open(gb_other).read().strip().rstrip(';'),
          'print("@@CONTAINED " + string(size(reduce(H, G)) == 0));', 'quit;']
    path = comp_own + ".cmpgb.sing"
    open(path, 'w').write("\n".join(sc) + "\n")
    p = subprocess.run(["Singular", "-q", "--no-warn", path], capture_output=True, text=True, timeout=1800,
                       preexec_fn=limits)
    return "@@CONTAINED 1" in p.stdout and "? error" not in p.stdout + p.stderr


def main():
    ca, ga, cb, gb = sys.argv[1:5]
    ab = check(ca, ga, gb)   # <gbB> in <gbA>
    ba = check(cb, gb, ga)   # <gbA> in <gbB>
    print("%s vs %s: B in A %s, A in B %s -> %s" % (os.path.basename(ga), os.path.basename(gb), ab, ba,
                                                   "SAME IDEAL" if ab and ba else "DIFFERENT"))


if __name__ == '__main__':
    main()
