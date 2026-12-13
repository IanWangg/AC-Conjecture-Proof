#!/usr/bin/env python3
"""Round 31 (hubs): which torus families contain a torus state adjacent to a
"double-W" state (W(beta,c), W(n*beta,b)) by one hub collapse?

W(a,b) = x^k y^a x^(1-k) y^b (k free).  In G_{W(beta,c)}:  x^k y^beta x^-k = u := y^-c x^-1,
so W(n*beta,b) = u^n x y^b = u^(n-1) y^(b-c)  (x = u^-1 y^-c).  The collapse partner
t = u^N y^M (N = n-1, M = b-c) is a torus relator of type T(|N|,|M|); the pair
(W(beta,c), t) is unimodular iff M + beta*N = +-1 (Prop A).

Key of a torus family Fam(f,[g]) (f of type T(p,q), f ~ A^p B^q in a basis A,B):
the conjugacy class of the image of g in Z/p * Z/q = <a,b | a^p, b^q>, taken up to
inversion and Aut of each factor (coarser than the R28/R30 key, so "no match" is safe).

For each target family we enumerate ALL collapse states (W(beta,c), t) with t of the
target type (beta forced by unimodularity, c mod |M|, k' in [-KMAX,KMAX]; the number of
syllables is 2|k'-1/2| unless c=0, so KMAX >= target length suffices: checked) and test
key equality.  Positive controls: G_k^(j) (Theorem 1 bridge passes through (T1,R)).
"""
import sys, itertools
from math import gcd

def red(w):
    out = []
    for ch in w:
        if out and out[-1] == ch.swapcase(): out.pop()
        else: out.append(ch)
    return ''.join(out)
def inv(w): return w[::-1].swapcase()
def pw(w, n): return red(w * n) if n >= 0 else red(inv(w) * (-n))

# ---------- free product Z/p * Z/q : list of (f, e), f in {0,1}, e mod order -------------
class FP:
    def __init__(s, p, q): s.o = (p, q)
    def mul(s, *ws):
        out = []
        for w in ws:
            for (f, e) in w:
                e %= s.o[f]
                if e == 0: continue
                if out and out[-1][0] == f:
                    e2 = (out[-1][1] + e) % s.o[f]; out.pop()
                    if e2: out.append((f, e2))
                else: out.append((f, e))
        return out
    def inv(s, w): return [(f, (-e) % s.o[f]) for (f, e) in reversed(w)]
    def pw(s, w, n):
        if n < 0: w, n = s.inv(w), -n
        return s.mul(*([w] * n))
    def cyc(s, w):
        w = list(w)
        while len(w) >= 2 and w[0][0] == w[-1][0]:
            f = w[0][0]; e = (w[0][1] + w[-1][1]) % s.o[f]
            w = w[1:-1]
            if e: w = [(f, e)] + w
        return w
    def key(s, w):
        """canonical necklace up to rotation, inversion, factor automorphisms"""
        w = s.cyc(w)
        if len(w) <= 1: return ('short', tuple(w))
        p, q = s.o
        units = [[u for u in range(1, o) if gcd(u, o) == 1] for o in s.o]
        best = None
        for ww in (w, s.cyc(s.inv(w))):
            n = len(ww)
            for r in range(n):
                rot = ww[r:] + ww[:r]
                if rot[0][0] != 0: continue
                for ua in units[0]:
                    for ub in units[1]:
                        t = tuple((f, (e * (ua if f == 0 else ub)) % s.o[f]) for (f, e) in rot)
                        if best is None or t < best: best = t
        return ('neck', best)

def image(word, img, G):
    """image of an F2 word under x->img['x'], y->img['y'] (FP words)"""
    out = []
    for ch in word:
        g = img[ch.lower()]
        out = G.mul(out, g if ch.islower() else G.inv(g))
    return out

def W(k, a, b): return red(pw('x', k) + pw('y', a) + pw('x', 1 - k) + pw('y', b))

# ---------- verification of hand-derived torus bases -----------------------------------
def subst(word, m):
    return red(''.join(m[ch] if ch.islower() else inv(m[ch.lower()]) for ch in word))
def cycred(w):
    w = red(w)
    while len(w) >= 2 and w[0] == w[-1].swapcase(): w = w[1:-1]
    return w
def is_torus_normal(w, p, q):
    """w (in letters a,b) cyclically equal to a^+-p b^+-q (or inverse)?"""
    w = cycred(w)
    for ww in (w, inv(w)):
        for r in range(len(ww)):
            z = ww[r:] + ww[:r]
            for sa in ('a', 'A'):
                for sb in ('b', 'B'):
                    if z == sa * p + sb * q: return True
    return False

def target(name, frozen, partner, p, q, xA, yA):
    """xA, yA: x and y written in the basis letters a (order p), b (order q) with
    frozen ~ a^p b^q.  Checks this, returns the key of partner."""
    fa = subst(frozen, {'x': xA, 'y': yA})
    assert is_torus_normal(fa, p, q), (name, frozen, fa)
    G = FP(p, q)
    def tofp(wd):
        return image(wd, {'a': [(0, 1)], 'b': [(1, 1)]}, G)
    img = {'x': tofp(xA), 'y': tofp(yA)}
    return G.key(image(partner, img, G)), len(G.cyc(image(partner, img, G)))

def collapse_keys(p, q, KMAX, Lwant=None):
    """all keys of collapse states (W(beta,c), u^N y^M) of type T(p,q) (unordered);
    if Lwant is given, only those whose cyclically reduced image has Lwant syllables"""
    res = {}
    G = FP(p, q)
    for (oN, oM) in ((p, q), (q, p)):
        for N in (oN, -oN):
            for M in (oM, -oM):
                for eps in (1, -1):
                    if (eps - M) % N: continue
                    beta = (eps - M) // N
                    # u has order |N|, y has order |M|; map to factor 0 (order p) / 1 (order q)
                    fu = 0 if oN == p else 1
                    fy = 1 - fu
                    if p == q: fu, fy = 0, 1
                    for c in range(oM):
                        u = [(fu, 1)]; yv = [(fy, 1)]
                        xb = G.mul(G.inv(u), G.pw(yv, -c))
                        for k in range(-KMAX, KMAX + 1):
                            w = G.mul(G.pw(xb, k), G.pw(yv, beta), G.pw(xb, 1 - k), G.pw(yv, c))
                            if Lwant is not None and len(G.cyc(w)) != Lwant: continue
                            kk = G.key(w)
                            res.setdefault(kk, []).append((k, beta, c, N, M))
    return res

def main():
    KMAX = 30
    T = []
    # G_k^(j) = (r_k, s_j), s_j=(xY)^j Y^(j+1): a = xY (order j), b = y (order j+1); x = ab
    for (k, j) in ((3, 3), (4, 3), (5, 3), (6, 3), (7, 3), (3, 4), (6, 4), (8, 5)):
        T.append(('G_%d^(%d) [control]' % (k, j), 'sj', W(k, -1, -1), red(pw('xY', j) + pw('y', -(j + 1))), j, j + 1, 'ab', 'b'))
    r3, r4 = W(3, -1, -1), W(4, -1, -1)
    t9 = 'xyyyxYYYYYY'          # (xy^3)^2 y^-9 : a = xy^3 (order 2), b = y (order 9), x = a b^-3
    T.append(('U18a T(2,9) family', 't', r3, t9, 2, 9, 'aBBB', 'b'))
    T.append(('V20a T(2,9) family', 't', r4, t9, 2, 9, 'aBBB', 'b'))
    # r_k = x^k Y X^(k-1) Y ~ z^2 x^-(2k-1), z = y x^(k-1): a = z (order 2), b = x (order 2k-1)
    T.append(('U18a T(2,5) family', 'r', t9, r3, 2, 5, 'b', 'aBB'))
    T.append(('V20a T(2,7) family', 'r', t9, r4, 2, 7, 'b', 'aBBB'))
    # E63 = (r3, xyxYYYxYYY), E122 = (r4, same); T(3,4) relator (xY^3)^3 y^4: a = xY^3 (3), b = y (4), x = a b^3
    t34 = 'xyxYYYxYYY'
    T.append(('E63 T(3,4) family', 't', r3, t34, 3, 4, 'abbb', 'b'))
    T.append(('E122 T(3,4) family', 't', r4, t34, 3, 4, 'abbb', 'b'))
    T.append(('E63 T(2,5) family', 'r', t34, r3, 2, 5, 'b', 'aBB'))
    T.append(('E122 T(2,7) family', 'r', t34, r4, 2, 7, 'b', 'aBBB'))
    # E141/E252/E253: f = xxxYXYXY ~ x^4 v^-3 with v = xy: a = v (order 3), b = x (order 4): x = b, y = B a
    f34 = 'xxxYXYXY'
    for (nm, part, P, mm) in (('E141', 'xyyxYYYYYYY', 9, 2), ('E252', 'xyyyxYYYYYYYY', 11, 3), ('E253', 'xyyxYYYYYYYYY', 11, 2)):
        T.append((nm + ' T(3,4) family', 'f', part, f34, 3, 4, 'b', 'Ba'))
        # partner (x y^m)^2 y^-P : a = x y^m (order 2), b = y (order P), x = a b^-m
        T.append((nm + ' T(2,%d) family' % P, 'g', f34, part, 2, P, 'a' + 'B' * mm, 'b'))
    cache = {}
    out = []
    for (nm, _, partner, frozen, p, q, xA, yA) in T:
        key, L = target(nm, frozen, partner, p, q, xA, yA)
        if (p, q) not in cache: cache[(p, q)] = collapse_keys(p, q, KMAX)
        hits = cache[(p, q)].get(key, [])
        assert L < 2 * KMAX - 2, "KMAX too small"
        out.append((nm, p, q, L, hits[:4], len(hits)))
        print('%-28s T(%d,%d)  key length %2d  collapse states with this key: %d %s' % (nm, p, q, L, len(hits), hits[:3]))
    return out

if __name__ == '__main__' and len(sys.argv) == 1:
    main()

# ---------------- census mode: all trivial-group classes of the R30 conjb summary ----------------
MOVES = [('x', 'xy'), ('x', 'Yx'), ('x', 'xY'), ('x', 'yx'), ('y', 'yx'), ('y', 'Xy'), ('y', 'yX'), ('y', 'xy')]
def apply_move(w, mv):
    v, img = mv
    m = {'x': 'x', 'y': 'y'}; m[v] = img
    return subst(w, m)

def torus_basis(f, g, maxbfs=20000):
    """find phi in Aut F2 with phi(f) ~ x^+-p y^+-q; return (p, q, phi(g)) or None"""
    f, g = cycred(f), red(g)
    def torus_form(w):
        w = cycred(w)
        for ww in (w, inv(w)):
            for r in range(len(ww)):
                z = ww[r:] + ww[:r]
                # z = x^p y^q with signs
                i = 0
                while i < len(z) and z[i] in 'xX' and z[i] == z[0]: i += 1
                rest = z[i:]
                if i >= 1 and rest and all(ch == rest[0] for ch in rest) and rest[0] in 'yY':
                    return (i, len(rest), 'x')
        return None
    # greedy reduction, then BFS on equal length
    from collections import deque
    start = (f, g)
    seen = {f: g}
    dq = deque([start])
    best = start
    while dq and len(seen) < maxbfs:
        cf, cg = dq.popleft()
        tf = torus_form(cf)
        if tf:
            p, q, _ = tf
            if p >= 2 and q >= 2 and gcd(p, q) == 1:
                # orient so that cf ~ x^p y^q up to signs: key needs x->a (order p), y->b (order q)
                return (p, q, cg)
            return ('degenerate', p, q)
        for mv in MOVES:
            nf = cycred(apply_move(cf, mv))
            if len(nf) <= len(cf) and nf not in seen:
                seen[nf] = red(apply_move(cg, mv))
                if len(nf) < len(cf):
                    dq.appendleft((nf, seen[nf]))
                else:
                    dq.append((nf, seen[nf]))
    return None

def census(path='results/round30_conjb_summary.txt', KMAX=30):
    import re, collections
    rows = collections.defaultdict(list)
    for line in open(path):
        t = line.split()
        if len(t) >= 11 and ',' in t[1] and t[-1].startswith('T(') and t[2].startswith('triv'):
            rows[t[0]].append(t)
    cache = {}
    stats = collections.Counter()
    lines = []
    for name in sorted(rows, key=lambda s: (len(s), s)):
        rs = rows[name]
        esc = any(r[6] != '-' for r in rs)
        r1, r2 = rs[0][1].split(',')
        fams = []
        for (f, g) in ((r1, r2), (r2, r1)):
            tb = torus_basis(f, g)
            if not tb or tb[0] == 'degenerate':
                fams.append(None); continue
            p, q, gg = tb
            G = FP(p, q)
            key = G.key(image(gg, {'x': [(0, 1)], 'y': [(1, 1)]}, G))
            L = len(G.cyc(image(gg, {'x': [(0, 1)], 'y': [(1, 1)]}, G)))
            if L >= 2 * KMAX - 2:
                fams.append((p, q, L, 'TOO LONG')); continue
            pq = (min(p, q), max(p, q))
            if (p, q) not in cache: cache[(p, q)] = collapse_keys(p, q, KMAX)
            hit = len(cache[(p, q)].get(key, []))
            fams.append((p, q, L, hit))
        hc = any(fm and fm[3] != 'TOO LONG' and fm[3] > 0 for fm in fams)
        cons = any(fm and abs(fm[0] - fm[1]) == 1 for fm in fams)
        stats[(esc, hc)] += 1
        lines.append('%-12s %-28s esc=%-5s types(R30)=%-22s base families %s  collapse-state=%s' %
                     (name, rs[0][1], esc, rs[0][-1][:22], fams, hc))
        print(lines[-1], flush=True)
    print('summary (escape known, base family contains a collapse state):', dict(stats))
    return lines, stats

if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == '--census':
    census()

def census_tsv(path, KMAX=30):
    """same as census() but reads 'name<TAB>r1,r2<TAB>escape<TAB>types' lines (untruncated sources,
    extracted from results/round30_conjb_scan_*.jsonl.gz)"""
    import collections
    cache = {}
    stats = collections.Counter()
    for line in open(path):
        name, srcw, esc, types = line.rstrip('\n').split('\t')
        esc = (esc == 'True')
        r1, r2 = srcw.split(',')
        fams = []
        for (f, g) in ((r1, r2), (r2, r1)):
            tb = torus_basis(f, g, maxbfs=200000)
            if not tb or tb[0] == 'degenerate':
                fams.append(None); continue
            p, q, gg = tb
            G = FP(p, q)
            im = image(gg, {'x': [(0, 1)], 'y': [(1, 1)]}, G)
            key, L = G.key(im), len(G.cyc(im))
            if L >= 2 * KMAX - 2:
                fams.append((p, q, L, 'TOO LONG')); continue
            if (p, q, L) not in cache: cache[(p, q, L)] = collapse_keys(p, q, KMAX, L)
            fams.append((p, q, L, len(cache[(p, q, L)].get(key, []))))
        hc = any(fm and fm[3] != 'TOO LONG' and fm[3] > 0 for fm in fams)
        stats[(esc, hc)] += 1
        print('%-12s %-32s esc=%-5s types(R30)=%-24s base families %s  collapse-state=%s' %
              (name, srcw, esc, types[:24], fams, hc), flush=True)
    print('summary (escape known, base family contains a collapse state):', dict(stats))

if __name__ == '__main__' and len(sys.argv) > 2 and sys.argv[1] == '--census-tsv':
    census_tsv(sys.argv[2])

def types_table(path, extra_escapes=('E273', 'E438')):
    """table of §3.2: escapes vs consecutive torus families (R30 type sets)"""
    import re
    rows = []
    for line in open(path):
        n, s, e, t = line.rstrip('\n').split('\t')
        ty = [(int(a), int(b)) for a, b in re.findall(r'T\((\d+),(\d+)\)', t)]
        esc = (e == 'True') or n in extra_escapes
        cons = any(abs(p - q) == 1 for p, q in ty)
        big = any(min(p, q) >= 3 for p, q in ty)
        rows.append((n, esc, cons, big))
    for lab, sel in (('consecutive family', lambda r: r[2]), ('no consecutive family', lambda r: not r[2]),
                     ('  ... with a T(p,q), p,q>=3', lambda r: (not r[2]) and r[3])):
        rs = [r for r in rows if sel(r)]
        print('%-30s classes %3d   escaping %3d   %s' % (lab, len(rs), sum(r[1] for r in rs),
              ' '.join(r[0] for r in rs) if lab.startswith('  ') else ''))

if __name__ == '__main__' and len(sys.argv) > 2 and sys.argv[1] == '--types':
    types_table(sys.argv[2])

def one(name, src):
    """single class, adaptive KMAX (used for E244, E405 whose T(2,3) keys exceed the census bound)"""
    r1, r2 = src.split(',')
    for (f, g) in ((r1, r2), (r2, r1)):
        tb = torus_basis(f, g, maxbfs=200000)
        if not tb or tb[0] == 'degenerate':
            print(name, f, 'not a torus relator (or not found)'); continue
        p, q, gg = tb
        G = FP(p, q)
        im = image(gg, {'x': [(0, 1)], 'y': [(1, 1)]}, G)
        L = len(G.cyc(im)); key = G.key(im)
        KM = L // 2 + 4
        ck = collapse_keys(p, q, KM, L)
        print(name, 'frozen', f, 'type', (p, q), 'key length', L, 'KMAX', KM,
              'collapse states with this key:', len(ck.get(key, [])), flush=True)

if __name__ == '__main__' and len(sys.argv) > 3 and sys.argv[1] == '--one':
    one(sys.argv[2], sys.argv[3])
