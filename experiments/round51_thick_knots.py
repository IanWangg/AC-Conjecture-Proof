#!/usr/bin/env python3
"""Round 51 (track thick): the three knots K_1, K_2, K_3 of given genus-3 S^3 diagrams (research/round-49-thick.md
section 4.2: M_k = H_alpha + 2-handles along beta_i, beta_j, pi_1 = <x,y,z | r_i, r_j>, meridian r_k), by the Fox-calculus
Alexander polynomial of experiments/round49_thick_knotscan.py (imported, unchanged), plus the per-curve facts used in
research/round-51-thick.md section 4: |r_k| (= |beta_k cap alpha|), and whether some generator occurs exactly once in r_k
(a visible destabilising pair (alpha_g, beta_k)).
Input lines (stdin): "name<TAB>triple[<TAB>...]" or "name triple"; output one line per input.
Usage: python3 -I -B round51_thick_knots.py < LIST
"""
import importlib.util
import os
import sys

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('knotscan', os.path.join(here, 'round49_thick_knotscan.py'))
ks = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ks)


def main():
    for line in sys.stdin:
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        f = line.replace('\t', ' ').split()
        name, R = f[0], f[1].split(',')
        D = []
        for k in range(3):
            i, j = [t for t in range(3) if t != k]
            d = ks.alexander(R[i], R[j])
            D.append('NA' if d is None else ks.fmt(d))
        once = []
        for k in range(3):
            g = [c for c in 'xyz' if sum(1 for ch in R[k] if ch.lower() == c) == 1]
            once.append(''.join(g) if g else '-')
        print(name, f[1], 'lens', ','.join(str(len(w)) for w in R), 'once', ','.join(once), 'Delta', ' | '.join(D))


if __name__ == '__main__':
    main()
