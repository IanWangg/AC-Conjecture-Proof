#!/usr/bin/env python3
"""round54_thick_tight.py -- Round 54, track thick.  Written for this round.

Non-triviality certificates for "tight" doubly-minimal-only orbits (no generator occurs exactly once in a relator),
the residue of Round 53 at m = 31 (results/round53_thick_m31.txt).

Observation used here (proved, elementary): some automorphism phi of F_3 makes a generator occur exactly once in
phi(r_i)  <=>  r_i is a primitive element of F_3 (if g occurs once, r_i ~ g^{+-1} w with w free in the other two
generators, so {r_i, a, b} is a basis; conversely phi(r_i) = g for some phi).  Primitivity is decided by Whitehead's
algorithm (a primitive cyclic word of length >= 2 has a length-reducing Whitehead automorphism).  For a primitive
relator, G = <a, b | phi(r_j), phi(r_k)> with g = 1, and the two-generator F_q-point scan of
round53_thick_fqvar.py (4 variables, ~0.05 s per prime) applies; the image is pulled back to the original key by
x -> rho'(phi(x)) (right action, round52_thick_certify.pull_back) and every ORIGINAL relator is re-evaluated.

Modes:
  --prim  < keys                       primitivity of each relator (PRIM / no) and the shortest transformed key
  --scan2 QLO QHI TLIM < keys          for keys with a primitive relator (or a <= 2-transvection substitution):
                                       F_q-point scan of the two-generator form, certificate pulled back
  --scan3b Q1,Q2,.. PAIRS TLIM < keys  three-generator F_q-point scan (round53_thick_fqvar.script3) for the listed q;
                                       positive-dimensional components are cut by up to 12 slices u = const
  --fast (with --prim / --scan2)       skip the <= 2-transvection substitution search (Whitehead descent only)
  --orders Q PAIR TIMEOUT < keys       Singular: eliminants E_X, E_Y, E_W (traces of A, B, C) of the three-generator
                                       representation variety over F_Q for one pair, and the n <= 600 with
                                       gcd(E, U_{n-1}(t/2)) != 1 (traces of elements with A^n = +-I); a trace whose
                                       eliminant divides the product of these factors has finite order at every point
Output certificate lines: key<TAB>QUOT PSL(2,q) (via ...) IMG Px ; Py ; Pz  (format of round48_thick_permcheck.py
after conversion to JSON).
"""
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import round53_thick_fqvar as F       # noqa: E402
import round52_thick_certify as C     # noqa: E402

LET = 'xyzXYZ'


def inv(w):
    return w[::-1].swapcase()


def red(w):
    st = []
    for c in w:
        if st and st[-1] == c.swapcase():
            st.pop()
        else:
            st.append(c)
    return ''.join(st)


def cyc(w):
    w = red(w)
    i, j = 0, len(w)
    while j - i >= 2 and w[i] == w[j - 1].swapcase():
        i += 1
        j -= 1
    return w[i:j]


def ap(phi, w):
    return ''.join(phi[c] if c.islower() else inv(phi[c.lower()]) for c in w)


def compose(phi, psi):
    """x -> psi(phi(x))"""
    return {g: red(ap(psi, phi[g])) for g in 'xyz'}


def whitehead_autos():
    out = []
    for a in LET:
        others = [c for c in LET if c.lower() != a.lower()]
        for mask in range(1, 1 << 4):
            A = set(o for k, o in enumerate(others) if mask >> k & 1)
            phi = {}
            for g in 'xyz':
                if g == a.lower():
                    phi[g] = g
                    continue
                s = g
                if g in A:
                    s = s + a
                if g.upper() in A:
                    s = inv(a) + s
                phi[g] = s
            out.append(phi)
    return out


WH = whitehead_autos()
FAST = '--fast' in sys.argv


def primitive(r):
    """greedy Whitehead descent: (phi, letter) with cyc(phi(r)) a single letter, or None (r not primitive)"""
    cur, phi = cyc(r), {g: g for g in 'xyz'}
    while len(cur) > 1:
        best = None
        for w in WH:
            n = cyc(ap(w, cur))
            if len(n) < len(cur) and (best is None or len(n) < len(best[0])):
                best = (n, w)
        if best is None:
            return None
        cur, phi = best[0], compose(phi, best[1])
    return phi, cur


def two_gen_forms(key, nsub=3, fast=False):
    """candidate (phi, phi(R)) with a generator occurring once in some relator: the identity if one already does,
    <= 2 transvections (round52_thick_certify.substitutions; skipped if fast) and the Whitehead descent of every
    primitive relator; shortest first"""
    R = key.split(',')
    out = []
    if F.reductions(key):
        out.append(({g: g for g in 'xyz'}, R))
    elif not fast:
        for phi, RR in C.substitutions(R, 5, nsub):
            out.append((phi, RR))
    for r in R:
        p = primitive(r)
        if p:
            phi = p[0]
            out.append((phi, [cyc(ap(phi, s)) for s in R]))

    def cost(c):
        reds = F.reductions(','.join(c[1]))
        return sum(len(w) for w in reds[0][3]) if reds else 10 ** 9
    out.sort(key=cost)
    seen, res = set(), []
    for phi, RR in out:
        k = ','.join(RR)
        if k not in seen and F.reductions(k):
            seen.add(k)
            res.append((phi, RR))
    return res


def perm_check(key, detail):
    """own re-evaluation of every relator on the permutation images (right action)"""
    head, img = detail.split(' IMG ', 1)
    parts = [t.strip() for t in img.split(';')]
    import re
    nums = [int(t) for t in re.findall(r'\d+', img)]
    n = max(nums) if nums else 1
    P = {g: C.parse_perm(parts[i], n) for i, g in enumerate('xyz')}
    Pi = {}
    for g in 'xyz':
        q = [0] * (n + 1)
        for i in range(1, n + 1):
            q[P[g][i]] = i
        Pi[g] = q
    for r in key.split(','):
        cur = list(range(n + 1))
        for c in r:
            m = P[c] if c.islower() else Pi[c.lower()]
            cur = [m[cur[i]] for i in range(n + 1)]
        if cur != list(range(n + 1)):
            return False
    return any(P[g] != list(range(n + 1)) for g in 'xyz')


def scan2_key(key, qlo, qhi, tlim, log):
    t0 = time.time()
    forms = two_gen_forms(key, fast=FAST)
    if not forms:
        return None, 'no two-generator form'
    per = tlim / max(1, min(len(forms), 2))
    for phi, RR in forms[:2]:
        k2 = ','.join(RR)
        print('# %s -> %s via %s' % (key, k2, ' '.join('%s:%s' % (g, phi[g]) for g in 'xyz')), file=log)
        log.flush()
        c = F.scan2(k2, qlo, qhi, 60, log=log, tlim=min(per, tlim - (time.time() - t0)))
        if c:
            det = C.pull_back(c[len('QUOT '):], phi)
            if not perm_check(key, det):
                print('# pull-back FAILED for %s' % key, file=log)
                continue
            return 'QUOT ' + det, 'ok'
        if time.time() - t0 > tlim:
            break
    return None, 'none'


def cheb_u(n, q):
    """coefficients (low to high) of U_{n-1}(t/2) mod q: roots t = 2cos(pi k/n), k = 1..n-1 (A^n = +-I, A != +-I)"""
    a, b = [1], [0, 1]          # U_0 = 1, U_1(t/2) = t
    if n == 1:
        return a
    for _ in range(n - 2):
        c = [0] + b              # t * U_k
        for i, v in enumerate(a):
            c[i] = (c[i] - v) % q
        a, b = b, [v % q for v in c]
    return b


def pmod(a, b, q):
    a = a[:]
    inv_l = pow(b[-1], q - 2, q)
    while len(a) >= len(b) and any(a):
        if a[-1] == 0:
            a.pop()
            continue
        f = a[-1] * inv_l % q
        s = len(a) - len(b)
        for i, v in enumerate(b):
            a[s + i] = (a[s + i] - f * v) % q
        a.pop()
    while a and a[-1] == 0:
        a.pop()
    return a


def pgcd(a, b, q):
    while b:
        a, b = b, pmod(a, b, q)
    return a


ORD_SCRIPT = r'''
ring S2 = %(q)d, (c1, c2, c3, c4, u, X, Y, W), dp;
ideal I2 = imap(R, I) + ideal(W - c1 - c4);
I2 = std(I2);
ideal EX = eliminate(I2, c1*c2*c3*c4*u*Y*W); ideal EY = eliminate(I2, c1*c2*c3*c4*u*X*W); ideal EW = eliminate(I2, c1*c2*c3*c4*u*X*Y);
proc coefs(poly f, int v) { matrix M = coeffs(f, var(v)); string s = ""; int i; for (i = 1; i <= nrows(M); i++) { s = s + string(M[i, 1]) + " "; } return(s); }
print("EX " + coefs(EX[1], 6)); print("EY " + coefs(EY[1], 7)); print("EW " + coefs(EW[1], 8));
'''


def orders_key(key, q, pair, timeout):
    base = F.script3(key, q, pair, task='probe').replace('quit;', '')
    s = base + (ORD_SCRIPT % {'q': q}) + '\nquit;\n'
    out = F.run_singular(s, timeout)
    res = {}
    for l in out.splitlines():
        for tag in ('EX', 'EY', 'EW'):
            if l.startswith(tag + ' '):
                res[tag] = [int(t) % q for t in l.split()[1:]]
    info = [l for l in out.splitlines() if l.startswith('DIM')]
    return res, (info[0] if info else ('TIMEOUT' if out == 'TIMEOUT' else 'ERR'))


def finite_orders(E, q, nmax=600):
    """n with gcd(E, U_{n-1}(t/2)) of positive degree; and whether E divides lcm of those factors (every root
    is the trace of an element of finite order)"""
    E = [c % q for c in E]
    while E and E[-1] == 0:
        E.pop()
    if len(E) <= 1:
        return [], False
    hits, rest = [], E[:]
    for n in range(2, nmax + 1):
        g = pgcd(rest, cheb_u(n, q), q)
        if len(g) > 1:
            hits.append((n, len(g) - 1))
            # remove the common roots (with multiplicity) from rest
            while len(g) > 1:
                rest = pdiv(rest, g, q)
                g = pgcd(rest, g, q)
    return hits, len(rest) <= 1


def pdiv(a, b, q):
    a = a[:]
    out = [0] * (len(a) - len(b) + 1)
    inv_l = pow(b[-1], q - 2, q)
    for s in range(len(a) - len(b), -1, -1):
        f = a[s + len(b) - 1] * inv_l % q
        out[s] = f
        for i, v in enumerate(b):
            a[s + i] = (a[s + i] - f * v) % q
    return out



SLICE3 = r"""
int nfound = 0; int tsl;
if (dim(I) == 0) { list P = pts(I, 7); int ip; for (ip = 1; ip <= size(P); ip++) { print("POINT3" + P[ip]); } nfound = size(P); }
else { if (dim(I) > 0) {
  for (tsl = 1; tsl <= %(nsl)d && nfound == 0; tsl++) {
    ideal J = std(I + ideal(%(var)s - (%(off)d + tsl)));
    if (dim(J) > 0) { J = std(J + ideal(c1 - (%(off)d + 2*tsl + 1))); }
    if (dim(J) == 0) { list P = pts(J, 7); int ip; for (ip = 1; ip <= size(P); ip++) { print("POINT3" + P[ip]); } nfound = size(P); kill P; kill ip; }
    kill J;
  }
} }
print("NFOUND " + string(nfound));
"""


def script3b(key, q, pair, nsl=12, var='u', off=0):
    """three-generator representation variety over F_q (as round53_thick_fqvar.script3), then F_q-points: directly
    if zero-dimensional, else on up to nsl slices var = off + t (t = 1..nsl), sliced again by c1 if needed"""
    s = F.script3(key, q, pair, task='probe').replace('quit;', '')
    return s + F.PTSN + (SLICE3 % {'nsl': nsl, 'var': var, 'off': off}) + '\nquit;\n'


def scan3b_key(key, qlist, pairs, tlim, log, nsl=12):
    t0 = time.time()
    for q in qlist:
        for pair in pairs:
            if time.time() - t0 > tlim:
                print('# %s: time limit at q=%d' % (key, q), file=log)
                return None
            out = F.run_singular(script3b(key, q, pair, nsl), max(10, tlim - (time.time() - t0)))
            pts = [l for l in out.splitlines() if l.startswith('POINT3')]
            info = [l for l in out.splitlines() if l.startswith('DIM')]
            print('# q=%d pair=%s %s points %d%s' % (q, pair, ' '.join(info), len(pts), ' TIMEOUT' if out == 'TIMEOUT' else ''), file=log)
            log.flush()
            for l in pts:
                vals = [int(t) for t in l.split()[1:8]]
                c, why = F.cert3(key, q, pair, vals)
                if c:
                    return c
    return None


def main():
    mode = sys.argv[1]
    rows = [l.rstrip('\n').split('\t')[0] for l in sys.stdin if l.strip() and not l.startswith('#')]
    if mode == '--prim':
        for key in rows:
            R = key.split(',')
            prim = []
            for i, r in enumerate(R):
                p = primitive(r)
                prim.append('r%d:%s' % (i + 1, 'PRIM' if p else 'no'))
            forms = two_gen_forms(key, fast=('--fast' in sys.argv))
            print('%s\t%s\t%s' % (key, ' '.join(prim), ','.join(forms[0][1]) if forms else '-'))
            sys.stdout.flush()
    elif mode == '--scan2':
        qlo, qhi, tl = int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
        for key in rows:
            c, why = scan2_key(key, qlo, qhi, tl, sys.stderr)
            print('%s\t%s' % (key, c if c else 'NONE %s q<=%d' % (why, qhi)))
            sys.stdout.flush()
    elif mode == '--scan3b':
        # --scan3b Q1,Q2,... PAIRS TLIM < keys
        qlist = [int(t) for t in sys.argv[2].split(',')]
        pairs = sys.argv[3].split(',')
        tl = float(sys.argv[4])
        for key in rows:
            c = scan3b_key(key, qlist, pairs, tl, sys.stderr)
            print('%s\t%s' % (key, c if c else 'NONE q in %s' % sys.argv[2]))
            sys.stdout.flush()
    elif mode == '--orders':
        q, pair, to = int(sys.argv[2]), sys.argv[3], float(sys.argv[4])
        for key in rows:
            res, info = orders_key(key, q, pair, to)
            parts = [info]
            for tag in ('EX', 'EY', 'EW'):
                if tag in res:
                    hits, full = finite_orders(res[tag], q)
                    parts.append('%s deg %d %s %s' % (tag, len(res[tag]) - 1, 'FINITE' if full else 'partial',
                                                      ','.join('%d^%d' % h for h in hits)))
            print('%s\t%s\t%s' % (key, pair, ' | '.join(parts)))
            sys.stdout.flush()


if __name__ == '__main__':
    main()
