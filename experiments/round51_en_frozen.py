#!/usr/bin/env python3
"""Round 51 en §2 (research/round-51-en.md): the frozen words of the closures and the possible exact family tests.
For every distinct frozen word s (C lines 'C id W s ...' of the given signatures; s is the relator of the node's group G_s, W the
class word, i.e. the partner) it computes
  * the Whitehead orbit key (round51_en_whitehead.py) and whether s lies in Aut(F2).(x^p y^q) (torus type, 2 <= p, q <= 64),
  * exponent sums (e_x, e_y), phi = (e_y, -e_x) : G_s -> Z when gcd = 1,
  * Lemma F (Round 47 exact, Brown): unique top and bottom of the phi-path => ker phi free of rank r = w + 1 - |phi(x)| - |phi(y)|,
  * the Alexander polynomial Delta(t) = (d s / d x)^phi (t - 1)/(t^phi(y) - 1) (Fox calculus) and whether every irreducible
    factor of Delta is cyclotomic.
Report §2, Proposition 2.1: if Lemma F holds and Delta is not a product of cyclotomic polynomials, then Z(G_s) = 1, so every
epimorphism of G_s with central kernel is injective; no frame G_s -> Z/p * Z/q or onto a triangle group with central kernel exists.
usage: round51_en_frozen.py SIGFILE [SIGFILE ...]"""
import sys, os
from math import gcd
from collections import Counter, defaultdict
import sympy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import round51_en_whitehead as WH

t = sympy.symbols('t')
TK = {}
for p in range(2, 65):
    for q in range(2, 65):
        if p + q <= 66: TK.setdefault(WH.orbit_key('x' * p + 'y' * q)[0], (p, q))

def pkey(w):
    return min(WH.canon(w.translate(str.maketrans('xXyY', p))) for p in WH.PERMS)

def expsums(w):
    return (w.count('x') - w.count('X'), w.count('y') - w.count('Y'))

def lemmaF(w):
    ex, ey = expsums(w)
    if gcd(ex, ey) != 1: return None
    a, b = ey, -ex
    st = {'x': a, 'X': -a, 'y': b, 'Y': -b}
    h = [0]
    for c in w[:-1]: h.append(h[-1] + st[c])
    M, m = max(h), min(h)
    ok = a != 0 and b != 0 and h.count(M) == 1 and h.count(m) == 1
    return ok, M - m, (M - m) + 1 - abs(a) - abs(b), a, b

def fox(w, a, b):
    st = {'x': a, 'X': -a, 'y': b, 'Y': -b}
    pref = 0; dx = Counter(); dy = Counter()
    for c in w:
        if c == 'x': dx[pref] += 1
        if c == 'X': dx[pref - a] -= 1
        if c == 'y': dy[pref] += 1
        if c == 'Y': dy[pref - b] -= 1
        pref += st[c]
    out = []
    for d in (dx, dy):
        ks = [k for k in d if d[k]]
        out.append(sympy.Integer(0) if not ks else sympy.expand(sum(v * t ** (k - min(ks)) for k, v in d.items() if v)))
    return out

def alexander(w):
    """Delta = gcd of the Fox derivatives under phi = (e_y, -e_x), normalised (no factor t, positive leading coefficient)"""
    ex, ey = expsums(w)
    Dx, Dy = fox(w, ey, -ex)
    G = sympy.gcd(Dx, Dy)
    P = sympy.Poly(G, t)
    while P.degree() > 0 and P.eval(0) == 0: P = sympy.Poly(sympy.cancel(P.as_expr() / t), t)
    if P.LC() < 0: P = -P
    facs = sympy.factor_list(P.as_expr())[1]
    cyclo = all(sympy.Poly(f, t).is_cyclotomic for f, _ in facs)
    return P, cyclo

def main():
    occ = defaultdict(Counter); ns = defaultdict(set)
    for sig in sys.argv[1:]:
        n = int(os.path.basename(sig).split('_')[1][2:])
        for l in open(sig):
            if l.startswith('C '):
                f = l.split(); k = pkey(f[3]); occ[k][sig] += 1; ns[k].add(n)
    rows = []
    for k in occ:
        ok_, L, sz = WH.orbit_key(k)
        tor = TK.get(ok_)
        F = lemmaF(k)
        if tor is not None: rows.append((k, 'torus', tor, F, None, None)); continue
        P, cyc = alexander(k) if F is not None else (None, None)
        rows.append((k, 'non-torus', (L, ok_ if len(ok_) <= 24 else ok_[:24] + '...'), F, P, cyc))
    print(f'signatures {len(sys.argv) - 1}; distinct frozen words (up to rotation, inversion, signed permutation) {len(rows)}')
    tally = Counter()
    for k, typ, info, F, P, cyc in sorted(rows, key=lambda r: (r[1], len(r[0]), r[0])):
        nl = sorted(ns[k]); cnt = sum(occ[k].values())
        if typ == 'torus':
            tally['torus'] += 1
            print(f'  TORUS x^{info[0]} y^{info[1]} type: {k} (len {len(k)}), C lines {cnt}, n in {nl[0]}..{nl[-1]}')
            continue
        fF = 'gcd(e_x,e_y) != 1' if F is None else (f'Lemma F holds: width {F[1]}, rank {F[2]}, phi=({F[3]},{F[4]})' if F[0] else f'Lemma F fails (phi=({F[3]},{F[4]}))')
        dd = '' if P is None else f'; Delta degree {P.degree()}, all factors cyclotomic: {cyc}'
        if F is not None and F[0]: tally['non-torus, Lemma F'] += 1
        if F is not None and F[0] and P is not None and P.degree() != F[2]: tally['RANK != deg Delta (check!)'] += 1
        if F is not None and F[0] and cyc is False: tally['non-torus, Lemma F, Delta non-cyclotomic => Z(G)=1'] += 1
        tally['non-torus'] += 1
        print(f'  non-torus: {k} (len {len(k)}, Whitehead-minimal length {info[0]}), C lines {cnt}, n in {nl[0]}..{nl[-1]}; {fF}{dd}')
    print('tally:', dict(tally))

if __name__ == '__main__':
    main()
