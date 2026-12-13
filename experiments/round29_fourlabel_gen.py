#!/usr/bin/env python3
"""Round 29 `fourlabel`: chart generator with extra four-label fusion-rule ansaetze.

Thin wrapper around experiments/round26_nilpotent_gen.py (which is not modified): it adds rules to
that module's FUSION4 table and then runs its main() with the given command line.  A rule is a set
of admissible unordered triads; every vertex class with a forbidden node triad is set to 0 before
King's ideal and the state sums are generated, so the chart is King's ideal restricted to the
closed subscheme where those classes vanish.

Extra rules (labels 0..3, trivial involution):
  ver11_<abcd>  four-label sub-charts of Ver_11^+: label i carries spin s_i (the digits abcd, an
                increasing 4-subset of {0,..,4}); a triad is admissible iff the spins satisfy the
                triangle inequality and s+s'+s'' <= 9 (SU(2)_9 integer-spin rule).  t = (-1)^{s_i}.
  so3_<k>       spins 0..3 with the triangle inequality and s+s'+s'' <= k.
  ver7p1        Ver_7^+ on labels 0 (spin 0), 3 (spin 1), 1 (spin 2), label 2 unrestricted: the
                admissible triads are the six Ver_7^+ triads 000, 033, 011, 333, 133, 113 and every
                triad containing label 2.
  fibz2         Fib x Vec_{Z/2}: 0 = (1,e), 1 = (tau,e), 2 = (1,g), 3 = (tau,g).
  ver5p2        Fib5 on labels 0 (unit), 3 (tau), labels 1, 2 unrestricted: admissible triads are
                000, 033, 333 and every triad containing 1 or 2.

  python3 -B round29_fourlabel_gen.py <colourset> <signs> <out.sing> --rule <rule> [gen options]
"""
import itertools
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import round26_nilpotent_gen as G  # noqa: E402


def spin_rule(spins, kmax):
    out = set()
    for tri in itertools.combinations_with_replacement(range(4), 3):
        s = sorted(spins[i] for i in tri)
        if s[2] <= s[0] + s[1] and sum(s) <= kmax:
            out.add(tuple(sorted(tri)))
    return out


def rules():
    R = {}
    for sub in itertools.combinations(range(5), 4):
        R['ver11_' + ''.join(map(str, sub))] = spin_rule(sub, 9)
    for k in range(3, 10):
        R['so3_%d' % k] = spin_rule((0, 1, 2, 3), k)
    v7 = {(0, 0, 0), (0, 3, 3), (0, 1, 1), (3, 3, 3), (1, 3, 3), (1, 1, 3)}
    R['ver7p1'] = v7 | {t for t in itertools.combinations_with_replacement(range(4), 3) if 2 in t}
    fib = {(0, 0, 0), (0, 1, 1), (1, 1, 1)}
    lab = {0: (0, 0), 1: (1, 0), 2: (0, 1), 3: (1, 1)}
    fz = set()
    for tri in itertools.combinations_with_replacement(range(4), 3):
        f = tuple(sorted(lab[i][0] for i in tri))
        g = sum(lab[i][1] for i in tri) % 2
        if f in fib and g == 0:
            fz.add(tri)
    R['fibz2'] = fz
    v5 = {(0, 0, 0), (0, 3, 3), (3, 3, 3)}
    R['ver5p2'] = v5 | {t for t in itertools.combinations_with_replacement(range(4), 3) if 1 in t or 2 in t}
    return R


def main():
    G.FUSION4.update(rules())
    if '--list' in sys.argv:
        for k, v in sorted(G.FUSION4.items()):
            print(k, len(v), sorted(v))
        return
    G.main()


if __name__ == '__main__':
    main()
