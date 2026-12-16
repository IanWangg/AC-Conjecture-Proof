#!/usr/bin/env python3
"""Round 46, track en: torus-ball seeds for the E(n) closure (research/round-46-en.md, section 2.1).

E(n) = (R_n, W_E), R_n = x^n y x^(1-n) y (T(2, 2n-1)), W_E = xyXYYYXYYYXyxyyy (T(2,5)).  The two base torus families are explored
in their own short frame, as the closure explores non-torus families: the undirected frozen ball of W_E (frozen) containing the
partner R_n, and the undirected frozen ball of R_n (frozen) containing the partner W_E, both at cap C + X (all rotation pairs,
experiments/round44_en_bball.cpp), keeping the words of length <= C (X = 0: the plain cap-C balls).  Every ball word w gives a
state {F, w} AC-equivalent to E(n) by moves with F frozen, hence with frame I, written as the closure seed line "F,w 1,0,0,1"
(experiments/round40_en_open.cpp reads "partner,frozen a,b,c,d"; a torus frozen word is skipped by the engine).
The base seed lines (Round 40 seeds) are copied first; with BASE = "-" no base seeds are written.
usage: python3 -B round46_en_tballseeds.py n C X BASE OUT BBALL
"""
import subprocess
import sys


def main():
    n, C, X, base, out, bball = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5], sys.argv[6]
    WE = 'xyXYYYXYYYXyxyyy'
    Rn = 'x' * n + 'y' + 'X' * (n - 1) + 'y'
    lines = [l.rstrip('\n') for l in open(base) if l.strip()] if base != '-' else []
    cnt = []
    for F, s in [(WE, Rn), (Rn, WE)]:
        ws = subprocess.run([bball, '--words'], input='%s %s %d\n' % (F, s, C + X), capture_output=True,
                            text=True).stdout.split()[4:]
        ws = [w for w in ws if len(w) <= C]
        cnt.append(len(ws))
        lines += ['%s,%s 1,0,0,1' % (F, w) for w in ws]
    open(out, 'w').write('\n'.join(lines) + '\n')
    print('n=%d C=%d X=%d: ball words of length <= C (W_E frozen, R_n frozen): %s; seed lines %d' % (n, C, X, cnt, len(lines)))


if __name__ == '__main__':
    main()
