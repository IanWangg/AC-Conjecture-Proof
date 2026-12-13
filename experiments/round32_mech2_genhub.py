#!/usr/bin/env python3
"""Round 32, track mech2: can generalised-hub two-hub collapse bridges (R31 Prop B) live in a trivial-group class?

Middle state (R31 Section 3.1): (W(b1, c1), W(n1*b1, e)) with W(a, b) = x^k y^a x^(1-k) y^b, c1 = n2*e,
p1 = |n1-1| >= 2, p2 = |n2-1| >= 2, unimodular iff e(1-n2) + b1(n1-1) = +-1; torus ends of types
T(p1, |e| p2) and T(p2, |b1| p1).  Genuine hubs (|b1| = |e| = 1) give consecutive ends (Cor. B1);
"generalised" means |b1| >= 2 or |e| >= 2.
For every parameter set in the given box and every k, GAP decides [G : <x>] by coset enumeration
(max cosets M); index 1 means G cyclic, hence trivial (det = +-1).
Usage: python3 round32_mech2_genhub.py B N K M [gap]
"""
import sys, subprocess
from math import gcd

def red(w):
    out = []
    for ch in w:
        if out and out[-1] == ch.swapcase(): out.pop()
        else: out.append(ch)
    return ''.join(out)
def pw(c, n): return c * n if n >= 0 else c.swapcase() * (-n)
def W(k, a, b): return red(pw('x', k) + pw('y', a) + pw('x', 1 - k) + pw('y', b))
def gw(w): return '*'.join({'x': 'x', 'X': 'x^-1', 'y': 'y', 'Y': 'y^-1'}[c] for c in w) or 'One(F)'

def main():
    Bm, Nm, Km, M = (int(a) for a in sys.argv[1:5])
    gap = sys.argv[5] if len(sys.argv) > 5 else 'gap'
    cases = []
    for b1 in range(-Bm, Bm + 1):
        for e in range(-Bm, Bm + 1):
            if b1 == 0 or e == 0 or (abs(b1) == 1 and abs(e) == 1): continue
            for n1 in range(-Nm, Nm + 2):
                for n2 in range(-Nm, Nm + 2):
                    p1, p2 = abs(n1 - 1), abs(n2 - 1)
                    if p1 < 2 or p2 < 2: continue
                    if abs(e * (1 - n2) + b1 * (n1 - 1)) != 1: continue
                    q1, q2 = abs(e) * p2, abs(b1) * p1
                    if q1 < 2 or q2 < 2: continue
                    c1 = n2 * e
                    for k in range(-Km, Km + 2):
                        r1, r2 = W(k, b1, c1), W(k, n1 * b1, e)
                        cases.append((b1, e, n1, n2, k, (p1, q1), (p2, q2), r1, r2))
    lines = ['F := FreeGroup("x","y");; x := F.1;; y := F.2;;']
    for c in cases:
        lines.append('t := CosetTableFromGensAndRels([x,y], [%s, %s], [x] : max := %d, silent := true);;' % (gw(c[7]), gw(c[8]), M))
        lines.append('if t = fail then Print("IDX -1\\n"); else Print("IDX ", Length(t[1]), "\\n"); fi;')
    lines.append('QUIT;')
    out = subprocess.run([gap, '-q', '-b', '-o', '2g'], input='\n'.join(lines) + '\n', capture_output=True, text=True).stdout
    idx = [int(l.split()[1]) for l in out.splitlines() if l.startswith('IDX ')]
    assert len(idx) == len(cases), (len(idx), len(cases), out[-500:])
    from collections import Counter
    cnt = Counter(); triv = []
    for c, i in zip(cases, idx):
        cnt['index 1 (trivial)' if i == 1 else ('undecided' if i == -1 else 'index > 1')] += 1
        if i == 1: triv.append(c)
    print('parameter box: |b1|,|e| <=', Bm, ' n1,n2 in [%d,%d]' % (-Nm, Nm + 1), ' k in [%d,%d]' % (-Km, Km + 1), ' max cosets', M)
    print('generalised middle states:', len(cases), dict(cnt))
    def cons(t): return abs(t[0] - t[1]) == 1
    for c in triv:
        b1, e, n1, n2, k, T1, T2, r1, r2 = c
        print('TRIVIAL  b1=%d e=%d n1=%d n2=%d k=%d  ends T%s %s / T%s %s   middle (%s, %s)'
              % (b1, e, n1, n2, k, T1, 'consecutive' if cons(T1) else 'NON-consecutive', T2,
                 'consecutive' if cons(T2) else 'NON-consecutive', r1, r2))

if __name__ == '__main__':
    main()
