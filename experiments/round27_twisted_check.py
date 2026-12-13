#!/usr/bin/env python3
"""Round 27, track twisted: independent second implementation of the twist-slope search.

(A) SLOPE MODE.  For every primitive u with max|u_i| <= H, an independent basis (p, q) with ab(p) = u is built by
    Euclid's algorithm (automorphisms y -> yx, x -> yx, and y -> Y; NOT Christoffel words), t is solved from chi,
    and the words w = p^a q p^(t-a) q, a in [-N, N], are tested with the WORD-LEVEL torus key of Round 26
    (experiments/round26_families_progression_check.py, an implementation independent of the C++ engines).
    The hidden reflection is M [[1,-t],[0,-1]] M^-1, M = [u | ab q].
(B) ENUMERATION MODE (uses no theory of this report).  All cyclic T(2,n) words of length <= L (n odd >= 3) are
    enumerated by breadth-first search in the Aut-orbit of x^n y^2 (four Whitehead maps and signed permutations,
    complete by peak reduction), carrying mu(phi) for w = phi(x^n y^2).  Every word with the family's torus key is
    a partner; its hidden reflection is computed DIRECTLY as Phi mu(phi) beta_n mu(phi)^-1 Phi^-1 and its twist
    slope as +-mu(phi)(1,0).
usage:
  python3 -B experiments/round27_twisted_check.py slopes FAMFILE H N REF > out
  python3 -B experiments/round27_twisted_check.py enum FAMFILE L REF > out
  python3 -B experiments/round27_twisted_check.py compare CPP_OUT PY_OUT [--maxheight H] [--maxlen L]
  REF = d6 | none | 'a,b,c,d;...'
"""
import sys, os, re, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
from round26_families_progression_check import torus_key, cyc_reduce, parse_ref, mul, inv   # Round 26 code

def fred(w):
    s = []
    for c in w:
        if s and s[-1] == c.swapcase(): s.pop()
        else: s.append(c)
    return ''.join(s)
def winv(w): return ''.join(c.swapcase() for c in reversed(w))
def wpow(w, k): return fred((w if k >= 0 else winv(w)) * abs(k))
def ab(w): return (w.count('x') - w.count('X'), w.count('y') - w.count('Y'))
def subst(w, img):  # img: dict letter -> word for x and y
    out = []
    for c in w:
        if c == 'x': out.append(img['x'])
        elif c == 'X': out.append(winv(img['x']))
        elif c == 'y': out.append(img['y'])
        else: out.append(winv(img['y']))
    return fred(''.join(out))

def basis(a, b):
    """(p, q) basis of F2 with ab(p) = (a, b); a >= 0, gcd = 1; independent Euclid construction"""
    if (a, b) == (1, 0): return 'x', 'y'
    if (a, b) == (0, 1): return 'y', 'x'
    if b < 0:
        p, q = basis(a, -b)
        sw = {'x': 'x', 'y': 'Y'}
        return subst(p, sw), subst(q, sw)
    if a >= b:      # alpha: x -> x, y -> yx maps slope (a-b, b) to (a, b)
        p, q = basis(a - b, b); img = {'x': 'x', 'y': 'yx'}
    else:           # beta: x -> yx, y -> y maps slope (a, b-a) to (a, b)
        p, q = basis(a, b - a); img = {'x': 'yx', 'y': 'y'}
    return subst(p, img), subst(q, img)

def mmul(*Ms):
    R = ((1, 0), (0, 1))
    for M in Ms: R = mul(R, M)
    return R
def pnorm(M):
    f = next(v for v in (M[0][0], M[0][1], M[1][0], M[1][1]) if v != 0)
    return M if f > 0 else tuple(tuple(-v for v in r) for r in M)
def mstr(M): return f'[[{M[0][0]},{M[0][1]}],[{M[1][0]},{M[1][1]}]]'

def read_fams(path):
    fams = []
    for line in open(path):
        if not line.startswith('FAMILY '): continue
        parts = line.split()
        label, P, Q, rep, fr = parts[1], int(parts[2]), int(parts[3]), parts[4], parts[5]
        a, b, c, d = map(int, fr.split(','))
        fams.append(dict(label=label, P=P, Q=Q, rep=rep, Phi=((a, b), (c, d))))
    return fams

def slopes_mode(famfile, H, N, refspec):
    G = parse_ref(refspec)
    inG = lambda M: M in G
    for F in read_fams(famfile):
        P, Q = F['P'], F['Q']; K = torus_key(F['rep'], P, Q); ex, ey = ab(F['rep']); chi0 = Q * ex - P * ey
        Phi = F['Phi']; Pi = inv(Phi)
        print(f'FAMILY {F["label"]} T({Q},{P}) chi0={chi0}')
        nsl = 0; found = 0
        slopes = [(1, 0), (0, 1)] + [(a, b) for a in range(1, H + 1) for b in range(-H, H + 1) if b != 0 and math.gcd(a, abs(b)) == 1]
        for (u1, u2) in slopes:
            nsl += 1
            p, q = basis(u1, u2)
            assert ab(p) == (u1, u2)
            q1, q2 = ab(q); assert u1 * q2 - u2 * q1 in (1, -1)
            chiu = Q * u1 - P * u2; chiq = Q * q1 - P * q2
            if chiu == 0: continue
            for eps in (1, -1):
                num = eps * chi0 - 2 * chiq
                if num % chiu: continue
                t = num // chiu
                sols = []
                for a in range(-N, N + 1):
                    w = cyc_reduce(wpow(p, a) + q + wpow(p, t - a) + q)
                    if torus_key(w, P, Q) == K: sols.append((a, 2 * a - t, len(w)))
                if not sols: continue
                M = ((u1, q1), (u2, q2))
                R = mmul(M, ((1, -t), (0, -1)), inv(M)); Rs = mmul(Phi, R, Pi)
                found += 1
                print(f'  PYSLOPE u=({u1},{u2}) eps={eps:+d} t={t} Rsrc={mstr(pnorm(Rs))} {"in-ref" if inG(Rs) else "OUTSIDE"} '
                      f'minlen={min(s[2] for s in sols)} sols={[(s[0], s[1]) for s in sols][:6]}')
        print(f'  pysummary {F["label"]}: slopes {nsl}, partner slopes {found}')

# ---------------------------------------------------------------- (B) enumeration with tracked automorphisms
def wh(k, s):
    m = [{'x': 'xy', 'X': 'YX'}, {'x': 'xY', 'X': 'yX'}, {'y': 'yx', 'Y': 'XY'}, {'y': 'yX', 'Y': 'xY'}][k]
    return cyc_reduce(''.join(m.get(c, c) for c in s))
WHM = [((1, 0), (1, 1)), ((1, 0), (-1, 1)), ((1, 1), (0, 1)), ((1, -1), (0, 1))]   # mu of x->xy, x->xY, y->yx, y->yX
SP = [({'x': 'y', 'X': 'Y', 'y': 'x', 'Y': 'X'}, ((0, 1), (1, 0))),     # swap
      ({'x': 'X', 'X': 'x'}, ((-1, 0), (0, 1))),                         # eps_x
      ({'y': 'Y', 'Y': 'y'}, ((1, 0), (0, -1)))]                         # eps_y
def least_rotation(s):
    """Booth's algorithm: index of the lexicographically least rotation, O(n)"""
    S = s + s; f = [-1] * len(S); k = 0
    for j in range(1, len(S)):
        sj = S[j]; i = f[j - k - 1]
        while i != -1 and sj != S[k + i + 1]:
            if sj < S[k + i + 1]: k = j - i - 1
            i = f[i]
        if sj != S[k + i + 1]:
            if sj < S[k]: k = j
            f[j - k] = -1
        else: f[j - k] = i + 1
    return k
def canon(s):
    a = least_rotation(s); r1 = s[a:] + s[:a]
    t = winv(s); b = least_rotation(t); r2 = t[b:] + t[:b]
    return min(r1, r2)

def enum_t2(L):
    """yield (word, n, mu(phi)) for every cyclic T(2,n) word of length <= L (one representative per cyclic class)"""
    for n in range(3, L - 1, 2):
        start = canon('x' * n + 'yy')
        seen = {start: ((1, 0), (0, 1))}
        queue = [start]
        # mu for the canonical representative: canon may have inverted the word; inversion only changes mu by
        # -I or by the stabiliser {+-I, +-beta_n}, which leave reflections and +-slopes unchanged
        i = 0
        while i < len(queue):
            cur = queue[i]; i += 1; M = seen[cur]
            outs = [(wh(k, cur), WHM[k]) for k in range(4)] + [(''.join(m.get(c, c) for c in cur), mm) for (m, mm) in SP]
            for (o, g) in outs:
                if not o or len(o) > L: continue
                c = canon(o)
                if c not in seen:
                    seen[c] = mul(g, M); queue.append(c)
        for w in queue: yield w, n, seen[w]

def enum_mode(famfile, L, refspec):
    G = parse_ref(refspec)
    fams = read_fams(famfile)
    for F in fams:
        F['K'] = torus_key(F['rep'], F['P'], F['Q']); F['hits'] = []
    count = 0; t25 = 0
    for (w, n, M) in enum_t2(L):
        count += 1
        if n == 5 and len(w) <= 13: t25 += 1
        for F in fams:
            if torus_key(w, F['P'], F['Q']) == F['K']:
                u = (M[0][0], M[1][0])
                rho = mmul(M, ((1, -n), (0, -1)), inv(M))
                Rs = mmul(F['Phi'], rho, inv(F['Phi']))
                F['hits'].append((u, n, len(w), Rs, w))
    print(f'# enumerated T(2,n) cyclic words of length <= {L}: {count}  (self-test: T(2,5) words of length <= 13: {t25}, Round 25 survey: 58)')
    for F in fams:
        print(f'FAMILY {F["label"]} T({F["Q"]},{F["P"]}) partners of length <= {L}: {len(F["hits"])}')
        bys = {}
        for (u, n, ln, Rs, w) in F['hits']:
            un = u if (u[0] > 0 or (u[0] == 0 and u[1] > 0)) else (-u[0], -u[1])
            bys.setdefault((un, pnorm(Rs)), []).append((ln, n, w))
        for (un, Rs), lst in sorted(bys.items()):
            lst.sort()
            print(f'  ENUM u=({un[0]},{un[1]}) Rsrc={mstr(Rs)} {"in-ref" if Rs in G or tuple(tuple(-v for v in r) for r in Rs) in G else "OUTSIDE"} '
                  f'count={len(lst)} minlen={lst[0][0]} n={sorted(set(x[1] for x in lst))} example={lst[0][2]}')

def compare(cppfile, pyfile, maxheight=None, maxlen=None):
    """every slope of the Python output must be in the C++ output with the same source reflection (mod +-I);
    and conversely within the common range"""
    def parse(path, tag):
        res = {}; fam = None
        for line in open(path):
            m = re.match(r'FAMILY (\S+)', line)
            if m: fam = m.group(1); res.setdefault(fam, {}); continue
            m = re.search(tag + r' u=\((-?\d+),(-?\d+)\).*?Rsrc=(\S+)', line)
            if m and fam:
                u = (int(m.group(1)), int(m.group(2)))
                if u[0] < 0 or (u[0] == 0 and u[1] < 0): u = (-u[0], -u[1])
                ml = re.search(r'minlen=(\d+)', line)
                res[fam].setdefault(u, set()).add((m.group(3), int(ml.group(1)) if ml else None))
        return res
    tagpy = 'ENUM' if 'ENUM' in open(pyfile).read() else 'PYSLOPE'
    A = parse(cppfile, 'SLOPE'); B = parse(pyfile, tagpy)
    bad = 0; agree = 0
    for fam in B:
        for u, s in B[fam].items():
            ra = {x[0] for x in A.get(fam, {}).get(u, set())}; rb = {x[0] for x in s}
            if maxheight is not None and max(abs(u[0]), abs(u[1])) > maxheight: continue
            if not rb <= ra: print(f'  MISMATCH {fam} slope {u}: python {rb} C++ {ra}'); bad += 1
            else: agree += 1
        if tagpy == 'PYSLOPE':
            for u, s in A.get(fam, {}).items():
                if maxheight is not None and max(abs(u[0]), abs(u[1])) > maxheight: continue
                if u not in B[fam]: print(f'  MISSING-IN-PYTHON {fam} slope {u}'); bad += 1
    print(f'# compare {cppfile} vs {pyfile} ({tagpy}): {agree} slope classes agree, {bad} mismatches')

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'slopes': slopes_mode(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5])
    elif mode == 'enum': enum_mode(sys.argv[2], int(sys.argv[3]), sys.argv[4])
    elif mode == 'compare':
        mh = ml = None
        if '--maxheight' in sys.argv: mh = int(sys.argv[sys.argv.index('--maxheight') + 1])
        compare(sys.argv[2], sys.argv[3], mh, ml)
