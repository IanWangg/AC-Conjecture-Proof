#!/usr/bin/env python3
"""Round 26, track families: exact decision of progression-type T(2,.) partners (Proposition 6.8).

For a family F of type (P,Q), P > Q >= 2, with standard relator x^P y^Q, frame Phi_F and torus key k_F
(the exact conjugacy invariant of the partner class in G_{P,Q} = <x,y | x^P y^Q>, normalised over inversion
and iota, format of torus_inv in experiments/round25_c4_orbit.cpp), Lemma 6.4 shows:
  * an x-progression T(2,.) partner x^a y X^b y needs Q odd and Q(a-b) = 2P +- 1, i.e. a - b = d;
    by Lemma 3.4 the candidates are w_a = x^a y X^(a-d) y, a = 0..P-1, and each has hidden reflection
    rho_x(F) = Phi_F [[1,-d],[0,-1]] Phi_F^-1;
  * a y-progression T(2,.) partner y^a x Y^b x needs P = 2Q +- 1 and a - b = 1; the candidates are
    y^a x Y^(a-1) x, a = 0..Q-1, each with reflection rho_y(F) = Phi_F [[-1,0],[-1,1]] Phi_F^-1.
The key is a complete conjugacy invariant (up to the normalisation), so F has such a partner iff k_F equals
the key of some candidate.  This script decides that for every family listed in skeleton outputs (FAM lines)
and census outputs (SEEDFAM lines), and tests rho_x, rho_y against the reference group.

usage: python3 -B experiments/round26_families_progression_check.py FILE REF [FILE REF ...]
       python3 -B experiments/round26_families_progression_check.py --keycheck FILE ...
       python3 -B experiments/round26_families_progression_check.py --formulacheck FILE ...
       REF = d6 | none | 'a,b,c,d;...' (generators; -I is added)"""
import re, sys

# ---------------------------------------------------------------- key (mirror of round25_c4_orbit.cpp torus_inv)
CODE = {'x': 0, 'X': 1, 'y': 2, 'Y': 3}
def cyc_reduce(w):
    s = []
    for c in w:
        if s and s[-1] == c.swapcase(): s.pop()
        else: s.append(c)
    i, j = 0, len(s)
    while j - i >= 2 and s[i] == s[j-1].swapcase(): i += 1; j -= 1
    return ''.join(s[i:j])

def torus_inv_one(w, P, Q):
    w = cyc_reduce(w)
    ex = w.count('x') - w.count('X'); ey = w.count('y') - w.count('Y')
    chi = Q * ex - P * ey
    syl = []
    for c in w:
        l = CODE[c]; g = l >> 1; e = -1 if (l & 1) else 1
        if syl and syl[-1][0] == g: syl[-1][1] += e
        else: syl.append([g, e])
    md = lambda g, e: e % (P if g == 0 else Q)
    for x in syl: x[1] = md(x[0], x[1])
    changed = True
    while changed:
        changed = False; nx = []
        for x in syl:
            if x[1] == 0: changed = True; continue
            if nx and nx[-1][0] == x[0]: nx[-1][1] = md(x[0], nx[-1][1] + x[1]); changed = True
            else: nx.append(list(x))
        if len(nx) >= 2 and nx[0][0] == nx[-1][0]:
            nx[0][1] = md(nx[0][0], nx[0][1] + nx[-1][1]); nx.pop(); changed = True
        syl = nx
    if not syl: return [0, chi]
    if len(syl) == 1: return [1, chi, syl[0][0], syl[0][1]]
    if syl[0][0] != 0: syl = syl[1:] + syl[:1]
    seq = [e for _, e in syl]; k = len(seq) // 2
    best = min(seq[2*r:] + seq[:2*r] for r in range(k))
    return [2, chi] + best

def torus_key(s, P, Q):
    v1 = ''.join(c.swapcase() for c in reversed(s)); v2 = s.swapcase(); v3 = s[::-1]
    return [P, Q] + min(torus_inv_one(v, P, Q) for v in (s, v1, v2, v3))

# ---------------------------------------------------------------- matrices
def mul(A, B):
    return ((A[0][0]*B[0][0]+A[0][1]*B[1][0], A[0][0]*B[0][1]+A[0][1]*B[1][1]),
            (A[1][0]*B[0][0]+A[1][1]*B[1][0], A[1][0]*B[0][1]+A[1][1]*B[1][1]))
def inv(A):
    det = A[0][0]*A[1][1]-A[0][1]*A[1][0]; assert det in (1, -1)
    return ((A[1][1]*det, -A[0][1]*det), (-A[1][0]*det, A[0][0]*det))
def closure(gens, limit=1000):
    el = [((1,0),(0,1))]; i = 0
    while i < len(el):
        for g in gens:
            p = mul(el[i], g)
            if p not in el:
                el.append(p)
                if len(el) > limit: raise RuntimeError('reference group not finite')
        i += 1
    return el
def parse_ref(s):
    if s == 'none': return [((1,0),(0,1)), ((-1,0),(0,-1))]
    if s == 'd6': gens = [((-1,0),(-1,1)), ((-1,3),(0,1))]
    else: gens = [((a,b),(c,d)) for a,b,c,d in (map(int, part.split(',')) for part in s.split(';'))]
    return closure(gens + [((-1,0),(0,-1))])

def pw(c, n): return c * n if n >= 0 else c.swapcase() * (-n)

def check_family(label, P, Q, key, Phi, G):
    Pi = inv(Phi); res = []
    for sgn in (1, -1):
        if Q % 2 == 1 and (2*P + sgn) % Q == 0:
            d = (2*P + sgn) // Q
            hits = [a for a in range(P) if torus_key(pw('x', a) + 'y' + pw('x', -(a - d)) + 'y', P, Q) == key]
            rho = mul(mul(Phi, ((1, -d), (0, -1))), Pi)
            res.append(('x', d, hits, rho, rho in G))
    for sgn in (1, -1):
        if P == 2*Q + sgn:
            hits = [a for a in range(Q) if torus_key(pw('y', a) + 'x' + pw('y', -(a - 1)) + 'x', P, Q) == key]
            rho = mul(mul(Phi, ((-1, 0), (-1, 1))), Pi)
            res.append(('y', 1, hits, rho, rho in G))
    return res

def main(path, refspec):
    G = parse_ref(refspec)
    print(f'# {path}  ref={refspec} |ref|={len(G)}')
    nf = nreal = nbad = npred_out = 0
    for line in open(path):
        m = re.match(r'FAM (\d+) T\((\d+),(\d+)\) key (\S+) frame \[\[(-?\d+),(-?\d+)\],\[(-?\d+),(-?\d+)\]\]', line)
        if m:
            label = f'fam {m.group(1)} T({m.group(2)},{m.group(3)})'
            key = list(map(int, m.group(4).split(','))); P, Q = key[0], key[1]
            Phi = ((int(m.group(5)), int(m.group(6))), (int(m.group(7)), int(m.group(8))))
        else:
            m = re.match(r'SEEDFAM (\d+) (\d+) (\S+) (-?\d+),(-?\d+),(-?\d+),(-?\d+)', line)
            if not m: continue
            P, Q = int(m.group(1)), int(m.group(2)); partner = m.group(3)
            key = torus_key(partner, P, Q)
            Phi = ((int(m.group(4)), int(m.group(5))), (int(m.group(6)), int(m.group(7))))
            label = f'seed T({Q},{P}) partner {partner}'
        nf += 1
        nsyl = (len(key) - 4) // 2 if key[2] == 2 else key[2]
        res = check_family(label, P, Q, key, Phi, G)
        parts = []
        for (kind, d, hits, rho, ok) in res:
            real = bool(hits)
            per = P if kind == 'x' else Q
            parts.append(f'{kind}-progression (d={d}): ' + (f'REALIZED for a = {hits} mod {per}' if real else 'none') + f', rho={rho} {"in ref" if ok else "outside ref"}')
            nreal += real; nbad += (real and not ok); npred_out += (not ok)
        print(f'  {label}: key chi={key[3]} syllables/kind={nsyl}; ' + ('; '.join(parts) if parts else 'no progression-type T(2,.) partner possible by Lemma 6.4'))
    print(f'  families: {nf}; progression types realized: {nreal}; predicted reflections outside ref: {npred_out}; REALIZED AND OUTSIDE REF: {nbad}')

def keycheck(paths):
    """cross-check torus_key against the C++ keys of all FAM lines whose representative partner is printed"""
    tot = bad = skipped = 0
    for f in paths:
        for line in open(f):
            m = re.match(r'FAM (\d+) T\((\d+),(\d+)\) key (\S+) frame .* rep ([xXyY]+)\s*$', line)
            if not m:
                skipped += line.startswith('FAM'); continue
            key = list(map(int, m.group(4).split(',')))
            tot += 1; bad += (torus_key(m.group(5), key[0], key[1]) != key)
    print(f'# keycheck: {tot} families compared with the C++ key, {bad} mismatches ({skipped} FAM lines with abbreviated rep skipped)')

def formulacheck(paths):
    """for every listed T(2,n) family first found through a progression-type partner (via word) of a listed parent,
    compare its hidden reflection Phi_child [[1,-n],[0,-1]] Phi_child^-1 (engine frames) with rho_x / rho_y of the parent"""
    tot = agree = 0
    neg = lambda A: tuple(tuple(-x for x in r) for r in A)
    for path in paths:
        fam = {}
        for line in open(path):
            m = re.match(r'FAM (\d+) T\((\d+),(\d+)\) key \S+ frame \[\[(-?\d+),(-?\d+)\],\[(-?\d+),(-?\d+)\]\] .* parent (-?\d+) via (\S+)', line)
            if m:
                fam[int(m.group(1))] = (int(m.group(2)), int(m.group(3)), ((int(m.group(4)), int(m.group(5))), (int(m.group(6)), int(m.group(7)))), int(m.group(8)), m.group(9))
        for fid, (p, q, Phi, parent, via) in fam.items():
            if p != 2 or parent not in fam: continue
            pp, pq, PhiP, _, _ = fam[parent]; P, Q = max(pp, pq), min(pp, pq)
            w = cyc_reduce(via); ys = [c for c in w if c in 'yY']; xs = [c for c in w if c in 'xX']
            if len(ys) == 2 and len(set(ys)) == 1:
                pred = [mul(mul(PhiP, ((1, -((2*P+t)//Q)), (0, -1))), inv(PhiP)) for t in (1, -1) if Q % 2 == 1 and (2*P+t) % Q == 0]
            elif len(xs) == 2 and len(set(xs)) == 1:
                pred = [mul(mul(PhiP, ((-1, 0), (-1, 1))), inv(PhiP))] if P in (2*Q+1, 2*Q-1) else []
            else:
                continue
            rho = mul(mul(Phi, ((1, -q), (0, -1))), inv(Phi))
            tot += 1; agree += any(rho == r or rho == neg(r) for r in pred)
    print(f'# formulacheck: {tot} progression-type T(2,.) children, {agree} agree with rho_x/rho_y of the parent (Prop. 6.7)')

if __name__ == '__main__':
    if sys.argv[1:2] == ['--keycheck']:
        keycheck(sys.argv[2:]); sys.exit(0)
    if sys.argv[1:2] == ['--formulacheck']:
        formulacheck(sys.argv[2:]); sys.exit(0)
    a = sys.argv[1:]
    if not a or len(a) % 2: print(__doc__); sys.exit(1)
    # self-test: the C4 progression words P_a = x^a y X^(a-3) y are x-progression partners of x^8 y^5
    assert torus_key('xxxxyXy', 8, 5) == torus_key(pw('x', 12) + 'y' + pw('x', -9) + 'y', 8, 5)
    for i in range(0, len(a), 2): main(a[i], a[i+1])
