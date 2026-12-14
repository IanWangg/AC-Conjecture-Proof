#!/usr/bin/env python3
"""Round 35 (levels): root-coordinate windows for width-(1,2) coordinates with a BS(1,2) vertex law of any conjugation
exponent s (u^ = a_1^s a_0^k a_1^-s a_0^l with |k| = 1, n = -l*k = +-2, after optional index reversal).

e_j := a_{j+1}^-s a_j a_{j+1}^s satisfies e_j^n = a_j and K_inf = <e_j | e_{j+1}^{ns} e_j e_{j+1}^{-ns} = e_j^n>
(research/round-35-levels.md section 3.3).  R^ (width 2 in a) becomes R_e = R^(a_h -> e_h^n) (width 2 in e), and K_m is
the colimit of the window groups W_e = <e0,e1,e2 | law(e0,e1), law(e1,e2), R_e^m> glued along <e0,e1 | law> (Theorem 2.4).
This script writes a GAP file with the cases; experiments/round35_levels_descent.g does the enumeration and descent.
Usage: python3 -B round35_levels_ewindow.py W12 OUT.g   (W12: lines 'tower uhat Rhat' from the width scan)
"""
import sys
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from round35_levels_rootscan import syllables


def parse(s):
    out = []
    for t in s.split('.'):
        inv = t.endswith("'")
        out.append((int(t[1:-1] if inv else t[1:]), -1 if inv else 1))
    return out


def bs12(uh):
    S = syllables(uh)
    if len(S) != 4:
        return None
    for rev in (False, True):
        T0 = [((1 - h) if rev else h, e) for h, e in S]
        for r in range(4):
            T = T0[r:] + T0[:r]
            if [h for h, _ in T] == [1, 0, 1, 0] and T[0][1] == -T[2][1] and abs(T[1][1]) == 1:
                s, k, l = T[0][1], T[1][1], T[3][1]
                n = -l * k
                if abs(n) == 2:
                    return rev, s, n
    return None


def gapword(letters):
    """letters: list of (index, exp) -> GAP word string in e0,e1,e2"""
    if not letters:
        return 'One(F)'
    return '*'.join('e%d^%d' % (h, e) for h, e in letters)


def main():
    src, out = sys.argv[1], sys.argv[2]
    cases = []
    for line in open(src):
        tw, us, Rs = line.split()
        uh, Rh = parse(us), parse(Rs)
        t = bs12(uh)
        if t is None:
            continue
        rev, s, n = t
        if rev:
            Rh = [(2 - h, e) for h, e in Rh]
        mn = min(h for h, _ in Rh)
        Rh = [(h - mn, e) for h, e in Rh]
        if max(h for h, _ in Rh) > 2:
            continue
        Re = [(h, n * e) for h, e in Rh]
        law = lambda j: [(j + 1, n * s), (j, 1), (j + 1, -n * s), (j, -n)]
        cases.append((tw, us, Rs, s, n, gapword(law(0)), gapword(law(1)), gapword(Re)))
    with open(out, 'w') as f:
        f.write('F := FreeGroup("e0","e1","e2"); e0 := F.1; e1 := F.2; e2 := F.3;\nECASES := [\n')
        f.write(',\n'.join('  ["%s", "%s", "%s", %d, %d, %s, %s, %s]' % c for c in cases))
        f.write('\n];\n')
    print(len(cases), 'cases written')


if __name__ == '__main__':
    main()
