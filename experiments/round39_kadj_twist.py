#!/usr/bin/env python3
"""Round 39 kadj: finite-quotient exclusion of Dehn-twist symmetries of base partners (twist case of (TW-infinity)).

Setting (research/round-39-kadj.md section 3).  G_P = <x, y | x^P y^2> (normal frame, P = 7 or 5), base class C_P = class
of c0 (P = 7) or c1 (P = 5) up to inversion (round38_twinf_partners).  With k = (P-1)/2, r = x^k y x^k y x and
p0 = x^k y x, (p0, r) is a basis of F2, ab(r) = (P, 2), chi(p0) = 1.  Proposition T: a base partner of type P with a
Dehn-twist symmetry is conjugate into K(n, e) = < p0 r^n, r^e p0 r^n r^-e > for some n in Z, e = +-1.
For an epimorphism pi: G_P -> Q onto a finite group, pi K(n, e) depends on n mod m = ord(pi r).  A residue (n mod m, e)
is BLOCKED by pi if the Q-conjugacy class of pi(c) does not meet pi K(n, e).  If, for each e, no n in Z is unblocked by
all quotients used, no base partner of type P has a Dehn-twist symmetry.

Input: the 'Q ...' lines of experiments/round39_kadj_twobs.g (GAP), with the permutation images of x and y and the list of
UNBLOCKED residues ('meets').  This script
  1. recomputes, independently of GAP, every residue that it uses as blocked: it builds pi(c), the full Q-conjugacy class of
     pi(c) (orbit under conjugation by the generators) and the subgroup pi K(n, e) (closure), and checks that they are
     disjoint; it also checks that x^P y^2 acts trivially (transitivity is not needed: classes are taken in the image group <pi x, pi y>);
  2. intersects the unblocked residue sets over the quotients (Chinese remainder theorem) and reports whether the
     intersection is empty for e = +1 and e = -1.
Usage: python3 round39_kadj_twist.py twobs_output.txt [max_quotients_to_verify]"""
import sys, re, math
from functools import reduce
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round38_twinf_partners import c0, c1

WORDS = {7: (c0, 'xxxyxxxyx', 'xxxyx'), 5: (c1, 'xxyxxyx', 'xxyx')}

def pmul(a, b):          # right action: i^(ab) = (i^a)^b
    return tuple(b[i] for i in a)

def pinv(a):
    r = [0] * len(a)
    for i, j in enumerate(a): r[j] = i
    return tuple(r)

def ev(w, gx, gy):
    n = len(gx); g = {'x': gx, 'X': pinv(gx), 'y': gy, 'Y': pinv(gy)}
    r = tuple(range(n))
    for ch in w: r = pmul(r, g[ch])
    return r

def closure(gens):
    n = len(gens[0]); e = tuple(range(n)); S = {e}; fr = [e]
    while fr:
        nf = []
        for h in fr:
            for g in gens:
                k = pmul(h, g)
                if k not in S: S.add(k); nf.append(k)
        fr = nf
    return S

def conj_class(c, gens):
    S = {c}; fr = [c]; ginv = [pinv(g) for g in gens]
    while fr:
        nf = []
        for h in fr:
            for g, gi in zip(gens, ginv):
                k = pmul(pmul(gi, h), g)
                if k not in S: S.add(k); nf.append(k)
        fr = nf
    return S

def transitive(gens):
    n = len(gens[0]); seen = {0}; fr = [0]
    while fr:
        i = fr.pop()
        for g in gens:
            for j in (g[i], pinv(g)[i]):
                if j not in seen: seen.add(j); fr.append(j)
    return len(seen) == n

def parse(fn):
    out = []
    for line in open(fn):
        if not line.startswith('Q '): continue
        f = line.split(); P = int(f[1]); m = int(f[4])
        meets = set()
        for a, b in re.findall(r'"(-?\d+):(-?\d+)"', line.split('meets=')[1].split(' x=')[0]):
            meets.add((int(a), int(b)))
        xs = [int(v) - 1 for v in re.search(r'x=\[([^\]]*)\]', line).group(1).split(',')]
        ys = [int(v) - 1 for v in re.search(r'y=\[([^\]]*)\]', line).group(1).split(',')]
        n = max(len(xs), len(ys)); xs += list(range(len(xs), n)); ys += list(range(len(ys), n))
        name = line.split()[2]
        out.append((P, name, m, meets, tuple(xs), tuple(ys)))
    return out

def verify_blocked(P, m, meets, gx, gy):
    """independently recompute blocked residues; returns set of blocked (n, e) or raises"""
    c, r, p0 = WORDS[P]
    rel = ev('x' * P + 'yy', gx, gy)
    assert rel == tuple(range(len(gx))), 'relator not trivial'
    pc = ev(c, gx, gy); pr = ev(r, gx, gy); pp = ev(p0, gx, gy)
    # order of pr
    k, z = 1, pr
    while z != tuple(range(len(gx))): z = pmul(z, pr); k += 1
    assert k == m, ('order mismatch', k, m)
    cls = conj_class(pc, [gx, gy])
    blocked = set()
    for n in range(m):
        prn = reduce(pmul, [pr] * n, tuple(range(len(gx))))
        g1 = pmul(pp, prn)
        for e in (1, -1):
            re_ = pr if e == 1 else pinv(pr)
            g2 = pmul(pmul(re_, g1), pinv(re_))
            H = closure([g1, g2])
            meet = not cls.isdisjoint(H)
            if meet != ((n, e) in meets):
                raise AssertionError(('GAP/Python disagree', P, m, n, e, meet))
            if not meet: blocked.add((n, e))
    return blocked

def main():
    fn = sys.argv[1]; maxv = int(sys.argv[2]) if len(sys.argv) > 2 else 10 ** 9
    Qs = parse(fn)
    for P in (7, 5):
        L = [q for q in Qs if q[0] == P]
        print('# P = %d: %d epimorphisms in the input' % (P, len(L)))
        for e in (1, -1):
            # greedy: residues mod M still unblocked
            M, R = 1, {0}; used = []
            cand = sorted(L, key=lambda q: len([1 for (n, ee) in q[3] if ee == e]) / q[2])
            for q in cand:
                _, name, m, meets, gx, gy = q
                U = {n for (n, ee) in meets if ee == e}
                if len(U) == m: continue
                M2 = M * m // math.gcd(M, m)
                R2 = {x for x in (a + M * j for a in R for j in range(M2 // M)) if x % m in U}
                if len(R2) * M >= len(R) * M2: continue      # no progress
                used.append(q); M, R = M2, R2
                if not R: break
            print('P=%d e=%+d: %d quotients used, modulus %d, unblocked residues left: %d' % (P, e, len(used), M, len(R)))
            for q in used[:maxv]:
                _, name, m, meets, gx, gy = q
                b = verify_blocked(P, m, meets, gx, gy)
                print('   verified %s (degree %d, ord(r) = %d): blocked for e=%+d: %s' % (name, len(gx), m, e,
                      sorted(n for (n, ee) in b if ee == e)))
            if R and len(R) <= 20: print('   unblocked residues mod %d: %s' % (M, sorted(R)))

if __name__ == '__main__' and not (len(sys.argv) > 1 and sys.argv[1] in ('--emit', '--check')):
    main()

# ---------------------------------------------------------------------------------------------------------------------
# Certificate mode.  A certificate line is
#   TWIST P name order m x=<perm, 0-based, comma separated> y=<perm> blocked+=<n,n,...> blocked-=<n,n,...>
# meaning: x -> X, y -> Y defines pi: G_P -> <X, Y>, m = ord(pi r), and for every listed n the class of pi(c) does not meet
# pi K(n, e).  The check recomputes all of this from the line alone and then checks that, for e = +1 and e = -1, the listed
# residues cover Z (every n in Z/lcm is blocked by some line).
#   python3 round39_kadj_twist.py --emit gap_output.txt > cert.txt     (minimal greedy cover, verified while emitting)
#   python3 round39_kadj_twist.py --check cert.txt
def emit(fn):
    Qs = parse(fn)
    print('# Round 39 kadj: finite quotients excluding Dehn-twist symmetries of base partners (research/round-39-kadj.md section 3.2)')
    print('# format: TWIST P name order m x=perm y=perm blocked+=residues blocked-=residues  (perms 0-based images, right action)')
    for P in (7, 5):
        L = [q for q in Qs if q[0] == P]
        chosen = []
        for e in (1, -1):
            M, R = 1, {0}
            cand = sorted(L, key=lambda q: (len([1 for (n, ee) in q[3] if ee == e]) / q[2], q[2]))
            for q in cand:
                m, meets = q[2], q[3]
                U = {n for (n, ee) in meets if ee == e}
                if len(U) == m: continue
                M2 = M * m // math.gcd(M, m)
                R2 = {v for v in (a + M * j for a in R for j in range(M2 // M)) if v % m in U}
                if len(R2) * M >= len(R) * M2: continue
                if q not in chosen: chosen.append(q)
                M, R = M2, R2
                if not R: break
        for q in chosen:
            _, name, m, meets, gx, gy = q
            b = verify_blocked(P, m, meets, gx, gy)
            order = len(closure([gx, gy]))
            print('TWIST %d %s %d %d x=%s y=%s blocked+=%s blocked-=%s' % (P, name, order, m, ','.join(map(str, gx)), ','.join(map(str, gy)),
                  ','.join(str(n) for n in sorted(n for (n, ee) in b if ee == 1)), ','.join(str(n) for n in sorted(n for (n, ee) in b if ee == -1))))

def check(fn):
    cover = {}
    for line in open(fn):
        if not line.startswith('TWIST'): continue
        f = line.split(); P = int(f[1]); name = f[2]; order = int(f[3]); m = int(f[4])
        kv = dict(t.split('=', 1) for t in f[5:])
        gx = tuple(int(v) for v in kv['x'].split(',')); gy = tuple(int(v) for v in kv['y'].split(','))
        bl = {1: [int(v) for v in kv['blocked+'].split(',') if v], -1: [int(v) for v in kv['blocked-'].split(',') if v]}
        assert len(closure([gx, gy])) == order, 'order'
        meets = {(n, e) for e in (1, -1) for n in range(m) if n not in bl[e]}
        b = verify_blocked(P, m, meets, gx, gy)       # raises unless every listed residue is blocked and every other one meets
        for e in (1, -1):
            cover.setdefault((P, e), []).append((m, set(bl[e])))
        print('OK %d %s order %d m %d blocked+ %s blocked- %s' % (P, name, order, m, bl[1], bl[-1]))
    allok = True
    for (P, e), L in sorted(cover.items()):
        M = reduce(lambda a, b: a * b // math.gcd(a, b), [m for m, _ in L], 1)
        un = [n for n in range(M) if not any(n % m in B for m, B in L)]
        print('P=%d e=%+d: modulus %d, unblocked residues %s' % (P, e, M, un if un else 'none'))
        allok &= not un
    print('ALL COVERED' if allok else 'NOT COVERED')

if __name__ == '__main__' and len(sys.argv) > 2 and sys.argv[1] in ('--emit', '--check'):
    (emit if sys.argv[1] == '--emit' else check)(sys.argv[2])
