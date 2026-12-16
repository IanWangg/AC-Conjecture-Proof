#!/usr/bin/env python3
"""Round 52 (track thick): candidate primes for PSL(2,q) images of a 2-generator 2-relator group from its SL(2,C)
character variety (research/round-52-thick.md section 2.3, pass 8).  Written for this round.

Input: an orbit key r1,r2,r3 (letters xXyYzZ) in which some generator g occurs exactly once in some relator r_i; then
g = (rest of r_i)^{-e} and G = <a, b | s, s'> with a, b the other two generators (the reduction of round48_thick_pslq).
For an absolutely irreducible representation rho: G -> SL(2, K), K a field, with traces (X, Y, Z) = (tr a, tr b, tr ab)
we use the normal form A = [[X, 1], [-1, 0]], B = [[Y - u, 1], [(Y - u) u - 1, u]] with u^2 + (X - Y) u + Z + 2 - XY = 0
(then tr B = Y, det B = 1, tr AB = Z).  rho(s) = e I (e = +-1) holds for an irreducible pair iff
tr(rho(s) M) = e tr(M) for M in {I, A, B, AB} (these span M_2(K) when <A, B> is irreducible).  The script writes a
Singular script that computes these trace polynomials (in Z[X, Y, Z]; the variable u cancels), saturates by the
irreducibility polynomial kappa = X^2 + Y^2 + Z^2 - XYZ - 4 (tr[A,B] - 2), and
prints the dimension and the factors of the eliminant in Z (one sign choice: see the comment in singular_script;
modular Groebner bases, Singular's modStd).  A prime q for which some factor of a zero-dimensional
component has a root mod q (and q does not divide its leading coefficient or discriminant) carries an F_q-point of
the character variety, i.e. a PSL(2,q) image (Brauer groups of finite fields are trivial); the script lists the first
such primes per factor.  These primes are only CANDIDATES: the certificate is then searched by round48_thick_pslq at
that single prime and checked by round48_thick_permcheck.py.

Usage: python3 -I -B round52_thick_charvar.py KEY QMAX > out.sing ; Singular -q < out.sing > out.txt ;
       python3 -I -B round52_thick_charvar.py --primes out.txt QMAX     (candidate primes)
"""
import re
import sys


def inv(w):
    return ''.join(c.swapcase() for c in reversed(w))


def reduce_pres(key):
    """the shortest 2-generator reduction: over all (relator, generator occurring once in it), the one whose two
    substituted relators have the least total length after free reduction"""
    best = None
    for opt in reduce_all(key):
        ln = sum(len(red(w)) for w in opt[1])
        if best is None or ln < best[0]:
            best = (ln, opt)
    return None if best is None else best[1]


def reduce_all(key):
    R = key.split(',')
    for i, r in enumerate(R):
        for g in 'xyz':
            pos = [k for k, c in enumerate(r) if c.lower() == g]
            if len(pos) == 1:
                k = pos[0]
                e = 1 if r[k] == g else -1
                vu = r[k + 1:] + r[:k]          # r ~ g^e (v u) cyclically -> g^e = (vu)^{-1}
                gexpr = inv(vu) if e == 1 else vu
                others = [h for h in 'xyz' if h != g]
                S = []
                for j, w in enumerate(R):
                    if j == i:
                        continue
                    s = ''
                    for c in w:
                        if c.lower() == g:
                            s += gexpr if c == g else inv(gexpr)
                        else:
                            s += c
                    S.append(s)
                yield others, S, (g, gexpr)


def red(w):
    out = []
    for c in w:
        if out and out[-1] == c.swapcase():
            out.pop()
        else:
            out.append(c)
    return ''.join(out)


def singular_script(key):
    rp = reduce_pres(key)
    if rp is None:
        return None
    (a, b), S, _ = rp
    S = [red(s) for s in S]
    L = ['LIB "elim.lib"; LIB "modstd.lib";', 'ring R = 0, (u, X, Y, Z), dp; short = 0;',
         'ideal Q0 = u^2 + (X - Y)*u + Z + 2 - X*Y; Q0 = std(Q0);',
         'matrix A[2][2] = X, 1, -1, 0;',
         'matrix Ai[2][2] = 0, -1, 1, X;',
         'matrix B[2][2] = Y - u, 1, (Y - u)*u - 1, u;',
         'matrix Bi[2][2] = u, -1, -(Y - u)*u + 1, Y - u;',
         'proc red2(matrix M) { int i; int j; for (i = 1; i <= 2; i++) { for (j = 1; j <= 2; j++) { M[i, j] = reduce(M[i, j], Q0); } } return(M); }',
         'proc tr2(matrix M) { return(reduce(M[1, 1] + M[2, 2], Q0)); }']
    lett = {a: 'A', a.upper(): 'Ai', b: 'B', b.upper(): 'Bi'}
    for k, s in enumerate(S):
        L.append('matrix W%d[2][2] = 1, 0, 0, 1;' % k)
        for c in s:
            L.append('W%d = red2(W%d * %s);' % (k, k, lett[c]))
        L.append('poly t%d1 = tr2(W%d); poly t%dA = tr2(W%d * A); poly t%dB = tr2(W%d * B); poly t%dC = tr2(W%d * A * B);'
                 % (k, k, k, k, k, k, k, k))
    L.append('ring S = 0, (X, Y, Z), dp; short = 0;')
    for k in range(2):
        for v in ('1', 'A', 'B', 'C'):
            L.append('poly s%d%s = imap(R, t%d%s);' % (k, v, k, v))
    L.append('poly kap = X^2 + Y^2 + Z^2 - X*Y*Z - 4;')
    # one sign choice suffices: the lifts A -> -A, B -> -B act on (X, Y, Z) by sign changes (which preserve
    # F_q-rationality) and change the signs (e0, e1) by the exponent-sum matrix mod 2, which is invertible because the
    # reduced presentation of a perfect group has exponent determinant +-1; so all four sign choices give the same
    # candidate primes (checked on Round 51's t12, t13, t14: four identical factor lists)
    for e0 in (1,):
        for e1 in (1,):
            L.append('ideal I = s01 - 2*(%d), s0A - (%d)*X, s0B - (%d)*Y, s0C - (%d)*Z, s11 - 2*(%d), s1A - (%d)*X, s1B - (%d)*Y, s1C - (%d)*Z;'
                     % (e0, e0, e0, e0, e1, e1, e1, e1))
            L.append('I = modStd(I); def SS = sat(I, kap); if (typeof(SS) == "list") { I = SS[1]; } else { I = SS; } kill SS; I = std(I);')
            L.append('print("SIGNS %d %d DIM " + string(dim(I)) + " VDIM " + string(vdim(I)));' % (e0, e1))
            L.append('if (dim(I) == 0) { ideal E = eliminate(I, X*Y); list F = factorize(E[1]); int ii; '
                     'for (ii = 1; ii <= size(F[1]); ii++) { if (deg(F[1][ii]) > 0) { print("FACTOR " + string(F[1][ii])); } } kill E; kill F; kill ii; }')
            L.append('kill I;')
    L.append('quit;')
    return '\n'.join(L)


def primes_upto(n):
    s = bytearray([1]) * (n + 1)
    s[0:2] = b'\x00\x00'
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]


def parse_poly_z(txt):
    """univariate integer polynomial in Z from Singular's string; returns dict exponent -> coefficient"""
    txt = txt.replace(' ', '')
    terms = re.findall(r'[+-]?[^+-]+', txt)
    co = {}
    for t_ in terms:
        m = re.fullmatch(r'([+-]?)(\d*)\*?(Z(\^(\d+))?)?', t_)
        if not m:
            raise ValueError('cannot parse term ' + t_)
        sign = -1 if m.group(1) == '-' else 1
        c = int(m.group(2)) if m.group(2) else 1
        e = 0 if not m.group(3) else (int(m.group(5)) if m.group(5) else 1)
        co[e] = co.get(e, 0) + sign * c
    return co


def has_root_mod(co, q):
    d = max(co)
    if co[d] % q == 0:
        return False
    return any(sum(c * pow(x, e, q) for e, c in co.items()) % q == 0 for x in range(q))


def main():
    if sys.argv[1] == '--primes':
        qmax = int(sys.argv[3])
        P = [q for q in primes_upto(qmax) if q >= 5]
        found = set()
        for line in open(sys.argv[2]):
            if line.startswith('FACTOR'):
                co = parse_poly_z(line.split(None, 1)[1].strip())
                qs = [q for q in P if has_root_mod(co, q)]
                print('FACTOR deg %d primes %s' % (max(co), ' '.join(map(str, qs[:12]))))
                found |= set(qs[:12])
            elif line.startswith('SIGNS'):
                print(line.strip())
        print('CANDIDATES ' + ' '.join(map(str, sorted(found))))
        return
    s = singular_script(sys.argv[1])
    if s is None:
        print('// no generator occurs exactly once in a relator')
        sys.exit(1)
    print(s)


if __name__ == '__main__':
    main()
