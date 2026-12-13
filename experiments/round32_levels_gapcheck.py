#!/usr/bin/env python3
"""Round 32 (levels): independent GAP check of explicit PSL(2, p^2) points of flip cokernels.

Reads "RESULT VERIFIED ..." lines printed by experiments/round32_levels_pgl2point.py (matrices A = rho(x),
B = rho(y) over F_{p^2} = F_p[s], s^2 = n, entries written as pairs (a, b) = a + b s) and writes a GAP script
that, with GAP's own finite-field arithmetic, checks
    det A = det B = 1,  W c = +-I,  c^m = +-I,  c^e != +-I for every proper divisor e of m,
    A B != +- B A (non-abelian image),
and prints the order of the projective image <A, B>/<+-I> (so M_m(W, c) maps onto a non-abelian group in
which c has order exactly m; M_m is then not cyclic).

Usage: python3 -B round32_levels_gapcheck.py RESULTFILE OUT.g ; gap -q -o 2g OUT.g < /dev/null
"""
import re
import sys


def gap_word(w):
    f = {'x': 'A', 'y': 'B', 'X': 'A^-1', 'Y': 'B^-1'}
    return '*'.join(f[ch] for ch in w) if w else 'One(A)'


def main():
    lines = [l for l in open(sys.argv[1]) if l.startswith('RESULT VERIFIED')]
    out = open(sys.argv[2], 'w')
    out.write('pm := function(M, I) return M = I or M = -I; end;;\n')
    for l in lines:
        kv = dict(re.findall(r'(\w+)=(\S+)', l))
        W, c, m, p, n = kv['W'], kv['c'], int(kv['m']), int(kv['p']), int(re.search(r'\(n=(\d+)\)', l).group(1))
        mats = re.findall(r'([AB])=(\[\[.*?\)\]\])', l)
        out.write('F := GF(%d^2);; s := First(Elements(F), e -> e^2 = %d*One(F));;\n' % (p, n))
        out.write('el := function(a, b) return a*One(F) + b*s; end;;\n')
        for name, mat in mats:
            pairs = re.findall(r'\((\d+), (\d+)\)', mat)
            e = ['el(%s,%s)' % pq for pq in pairs]
            out.write('%s := [[%s, %s], [%s, %s]];;\n' % (name, e[0], e[1], e[2], e[3]))
        divs = [d for d in range(1, m) if m % d == 0]
        out.write('I := IdentityMat(2, F);; Cw := %s;; Wc := %s;;\n' % (gap_word(c), gap_word(W + c)))
        out.write('ok := DeterminantMat(A) = One(F) and DeterminantMat(B) = One(F) and pm(Wc, I) and '
                  'pm(Cw^%d, I) and ForAll(%s, e -> not pm(Cw^e, I)) and not pm(A*B*A^-1*B^-1, I);;\n'
                  % (m, divs))
        # projective image as a permutation group on the projective line over F_{p^2}
        out.write('pts := NormedRowVectors(F^2);; act := Action(Group(A, B), pts, OnLines);; pz := Size(act);;\n')
        out.write('Print("GAPCHECK W=%s c=%s m=%d p=%d ok=", ok, " |projective image|=", pz, '
                  '" |PSL(2,%d)|=", %d*(%d^2-1)/2, " simple=", IsSimple(act), "\\n");\n' % (W, c, m, p, p, p, p))
    out.write('QUIT;\n')


if __name__ == '__main__':
    main()
