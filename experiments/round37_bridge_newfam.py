#!/usr/bin/env python3
"""Round 37, track bridge (research/round-37-bridge.md, section 3.4): statement (a) on the distance-1 classes that the
exact slices find but the Round 35 bwl-30 grid misses.

Step 1 (jobs):  python3 round37_bridge_newfam.py jobs WLMAX SIGFILE SLICE0 a,b,c,d SLICE1 a,b,c,d > jobs.txt
  For every Aut-class m of a non-torus slice partner s with WL <= WLMAX that is absent from SIGFILE, take the first slice
  word s of that class, move the pair (T, s) by greedy pair-length descent phi (Whitehead moves) to (T', s'), and print
  "s' T' P" with P = M . mu(theta_i)^-1 . mu(phi)^-1 the frame in the Round 35 program frame (M = 1,-1,-3,2).
  The family Fam(s', [T']) is then explored by round36_torus_open --node s',T',P (see round37_bridge_runnew.sh).
Step 2 (keys):  python3 round37_bridge_newfam.py keys OUTFILE
  For every T(2,.) end state "E W|t T(2,P) refl" in OUTFILE: Round 26/30 key of (t, W) (normalise t to x^P y^2,
  joint necklace/chi key) and comparison with the two base keys.
"""
import sys, collections
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from round36_peak_wh import cred, ccanon, apply, compose, mat, mmul, minv, pnorm, WH, wmin, level, stab
M = (1, -1, -3, 2)

def pairmin_phi(r, s):
    r = cred(r); s = cred(s); phi = ('x', 'y')
    while True:
        best = None
        for g in WH[:4]:
            r2 = cred(apply(g, r)); s2 = cred(apply(g, s))
            if len(r2) + len(s2) < len(r) + len(s) and (best is None or len(r2) + len(s2) < best[0]):
                best = (len(r2) + len(s2), r2, s2, g)
        if best is None: return r, s, phi
        _, r, s, g = best; phi = compose(g, phi)

_canon = {}
def canon(s):
    m1, phi1 = wmin(s); k1 = ccanon(m1)
    if k1 not in _canon:
        seen, edges = level(m1); _canon[k1] = min(seen)
    return _canon[k1], len(m1)

if sys.argv[1] == 'jobs':
    WLMAX = int(sys.argv[2]); sig = sys.argv[3]
    pairs = [(sys.argv[i], tuple(int(t) for t in sys.argv[i + 1].split(','))) for i in range(4, len(sys.argv), 2)]
    grid = set()
    for line in open(sig):
        if line.startswith('C '):
            Wp = line.split()[2]
            if len(wmin(Wp)[0]) <= WLMAX: grid.add(canon(Wp)[0])
    done = set(); n = 0
    for fn, th in pairs:
        T = 'x' * {(1, 3, 0, 1): 7, (-8, 3, -3, 1): 5}[th] + 'yy'
        for line in open(fn):
            w, tag = line.split()
            if tag == 'T' or int(tag) > WLMAX: continue
            m, wl = canon(w)
            if m in grid or m in done: continue
            done.add(m)
            T2, s2, phi = pairmin_phi(T, w)
            assert ccanon(apply(phi, T)) == ccanon(T2) and ccanon(apply(phi, w)) == ccanon(s2)
            P = pnorm(mmul(M, mmul(minv(th), minv(mat(phi)))))
            print(s2, T2, ','.join(map(str, P)), wl, m, fn)
            n += 1
    print('# jobs', n, file=sys.stderr)
else:
    from round36_peak_wh import inv, WH
    # torus_normalize copied from round36_peak_ekeys.py (that module runs a script body on import)
    _tn = {}
    def torus_normalize(t):
        """automorphism theta with theta(t) ~ (x^P y^2)^{+-1} cyclically; returns (P, theta)"""
        k = ccanon(t)
        if k in _tn: return _tn[k]
        m, phi = wmin(t)
        # BFS over the level of m tracking automorphisms
        start = cred(m); seen = {ccanon(start): (start, phi)}; order = [ccanon(start)]; i = 0
        res = None
        while i < len(order):
            u, th = seen[order[i]]; i += 1
            # two syllables x^{+-a} y^{+-b}?
            for cand in [u, inv(u)]:
                for r in range(len(cand)):
                    c = cand[r:] + cand[:r]
                    if c.count('x') + c.count('X') + c.count('y') + c.count('Y') != len(c): continue
                    # pattern x^P y^2 exactly
                    P = c.count('x')
                    if P >= 3 and c == 'x' * P + 'yy': res = (P, th); break
                if res: break
            if res: break
            for g in WH:
                o = cred(apply(g, u))
                if len(o) != len(start): continue
                kk = ccanon(o)
                if kk not in seen: seen[kk] = (o, compose(g, th)); order.append(kk)
        if res is None:
            # try swapping to get x^P y^2 from y^P x^2 etc. by applying signed permutations at the end
            for u_k in order:
                u, th = seen[u_k]
                for g in [('y', 'x'), ('X', 'y'), ('x', 'Y'), ('Y', 'x'), ('y', 'X'), ('X', 'Y'), ('Y', 'X')]:
                    o = cred(apply(g, u))
                    for cand in [o, inv(o)]:
                        for r in range(len(cand)):
                            c = cand[r:] + cand[:r]; P = c.count('x')
                            if P >= 3 and c == 'x' * P + 'yy': res = (P, compose(g, th)); break
                        if res: break
                    if res: break
                if res: break
        _tn[k] = res
        return res
    sys.path.insert(0, __file__.rsplit('/', 1)[0])
    from round37_bridge_keyfix import fullkey
    c0 = 'xyXYXXXYXXXYXXXXYXXXYXXXYXyxxxxyxxxyxxxyxxx'; c1 = 'YXXXYXXXYXXYXXXYXXXYXXYXXXYXXXYxyxxyxxxyxxxyxxyxxxyxxxyxxyx'
    base = {7: fullkey(7, c0), 5: fullkey(5, c1)}
    print('# base keys: P=7', base[7], ' P=5', base[5])
    keys = collections.Counter(); n = 0
    for line in open(sys.argv[2]):
        if not line.startswith('E '): continue
        Wt = line.split()[1]; W, t = Wt.split('|')
        P, th = torus_normalize(t)
        k = fullkey(P, cred(apply(th, W)))
        keys[(P, k)] += 1; n += 1
    print('# T(2,.) end states:', n, ' distinct (P, key):', len(keys))
    for (P, k), c in sorted(keys.items(), key=lambda z: -z[1]): print('KEY', P, k, c, 'BASE' if base.get(P) == k else 'NEW')
    print('# end states with a non-base key:', sum(c for (P, k), c in keys.items() if base.get(P) != k))
