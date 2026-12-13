#!/usr/bin/env python3
"""Round 27 (cokernel track): exact Britton reduction in BS(3,4) = <a, t | t^-1 a^3 t = a^4>
and the "Theorem W" ellipticity test.

Two BS(3,4) coordinates of AK(3) (both Lean-certified AC-equivalences in F2):
  C' : F2/<<C'>> = BS(3,4) via  x -> t^2 a^3,  y -> t      (t = y, a = c = x^-1y^-1xy)
  R2 : F2/<<x^-1y^3xy^-4>> = BS(3,4) via  x -> t,  y -> a
A word w is *elliptic* in a coordinate if its image is conjugate to a^k with k != 0.  By Collins'
lemma this holds iff the cyclic Britton reduction of the image has no t-letters (and k != 0).

Theorem W (report section 4): if phi(w) has finite order and alpha(w) is elliptic in a
coordinate for some alpha in Aut(F2), then phi does not obstruct AK(3).

Usage:
  python3 -B experiments/round27_cokernel_britton.py --selftest
  python3 -B experiments/round27_cokernel_britton.py --depth 4 --maxlen 40
"""
import argparse, sys

INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
def inv(w): return ''.join(INV[c] for c in reversed(w))
def fr(w):
    st = []
    for c in w:
        if st and st[-1] == INV[c]: st.pop()
        else: st.append(c)
    return ''.join(st)
def cyc(w):
    w = fr(w)
    while len(w) >= 2 and w[0] == INV[w[-1]]:
        w = w[1:-1]
    return w
def canon(w):
    """canonical representative of the cyclic word of w up to inversion"""
    w = cyc(w)
    if not w: return ''
    cands = []
    for u in (w, inv(w)):
        for i in range(len(u)):
            cands.append(u[i:] + u[:i])
    return min(cands)
def ev(w): return (w.count('x') - w.count('X'), w.count('y') - w.count('Y'))

P, Q = 3, 4   # t^-1 a^P t = a^Q

def image(w, coord):
    """list of syllables: ('a', k) or ('t', +-1)"""
    if coord == 'C':
        m = {'x': [('t', 1), ('t', 1), ('a', 3)], 'X': [('a', -3), ('t', -1), ('t', -1)],
             'y': [('t', 1)], 'Y': [('t', -1)]}
    else:
        m = {'x': [('t', 1)], 'X': [('t', -1)], 'y': [('a', 1)], 'Y': [('a', -1)]}
    out = []
    for c in w:
        out += m[c]
    return out

def cyclic_form(syl):
    """cyclic sequence [(eps_i, k_i)]: t^{eps_1} a^{k_1} t^{eps_2} a^{k_2} ... (cyclically);
    returns (seq, total_a) where total_a is used when there are no t letters"""
    ts, ks = [], []
    lead = 0
    cur = None
    for s in syl:
        if s[0] == 'a':
            if cur is None: lead += s[1]
            else: ks[-1] += s[1]
        else:
            ts.append(s[1]); ks.append(0); cur = True
    if not ts:
        return [], lead
    ks[-1] += lead      # wrap the leading a-power to the end (cyclic)
    return list(zip(ts, ks)), None

def cyclic_reduce(seq):
    seq = list(seq)
    changed = True
    while changed and seq:
        changed = False
        n = len(seq)
        for i in range(n):
            e1, k1 = seq[i]
            e2, k2 = seq[(i + 1) % n]
            if n == 1:
                break
            pinch = None
            if e1 == -1 and e2 == 1 and k1 % P == 0: pinch = k1 // P * Q
            if e1 == 1 and e2 == -1 and k1 % Q == 0: pinch = k1 // Q * P
            if pinch is None: continue
            # remove letters i and i+1; the a-power pinch joins k_{i-1} and k_{i+1}
            if n == 2:
                # t^{e_i} a^{k_i} t^{e_j} a^{k_j} -> a^{pinch + k_j} (cyclically)
                return [], pinch + seq[(i + 1) % n][1]
            j = (i + 1) % n
            prev = (i - 1) % n
            newk = seq[prev][1] + pinch + seq[j][1]
            new = []
            for idx in range(n):
                if idx in (i, j): continue
                if idx == prev: new.append((seq[prev][0], newk))
                else: new.append(seq[idx])
            # keep cyclic order starting after prev
            seq = new
            changed = True
            break
    return seq, None

def elliptic(w, coord):
    seq, tot = cyclic_form(image(w, coord))
    if not seq:
        return (tot != 0), tot, 0
    seq, tot = cyclic_reduce(seq)
    if not seq:
        return (tot != 0), tot, 0
    return False, None, len(seq)

AUTS = {  # images of (x, y)
    'swap': ('y', 'x'), 'invx': ('X', 'y'), 'invy': ('x', 'Y'),
    'x>xy': ('xy', 'y'), 'x>xY': ('xY', 'y'), 'x>yx': ('yx', 'y'), 'x>Yx': ('Yx', 'y'),
    'y>yx': ('x', 'yx'), 'y>yX': ('x', 'yX'), 'y>xy': ('x', 'xy'), 'y>Xy': ('x', 'Xy'),
}
def apply_aut(img, w):
    m = {'x': img[0], 'X': inv(img[0]), 'y': img[1], 'Y': inv(img[1])}
    return fr(''.join(m[c] for c in w))

def search(R, depth, maxlen):
    """BFS over automorphic images of R (cyclic words); return first elliptic hit."""
    start = canon(R)
    seen = {start: []}
    frontier = [start]
    hits = []
    for d in range(depth + 1):
        for w in frontier:
            for coord in ('C', 'R'):
                ok, k, tl = elliptic(w, coord)
                if ok:
                    hits.append((w, coord, k, seen[w]))
            if hits:
                return hits, len(seen)
        if d == depth: break
        nf = []
        for w in frontier:
            for name, img in AUTS.items():
                u = canon(apply_aut(img, w))
                if len(u) > maxlen or u in seen: continue
                seen[u] = seen[w] + [name]
                nf.append(u)
        frontier = nf
    return hits, len(seen)

def comm(a, b): return fr(inv(a) + inv(b) + a + b)   # [a,b] = a^-1 b^-1 a b

def selftest():
    # c = [x,y] is elliptic (a^1) in C'; C' itself maps to 1
    assert elliptic('XYxy', 'C')[0]
    assert elliptic('XYxyXYxyXYxyXyy', 'C') == (False, 0, 0)
    # r2 maps to 1 in R2
    assert elliptic('XyyyxYYYY', 'R') == (False, 0, 0)
    # t-exponent nonzero words are never elliptic
    for w in ['x', 'y', 'xy', 'xyxYXY', 'xxxYYYY']:
        assert not elliptic(w, 'C')[0] or ev(w) == (0, 0)
    # BS conjugacy: t^-1 a^3 t = a^4 in R2; c = a^1 in C'
    assert elliptic('Xyyyx', 'R') == (True, 4, 0)
    assert elliptic('XYxy', 'C') == (True, 1, 0)
    # t a^4 t^-1 a^-3 is trivial (wrap-around pinch)
    assert elliptic('xyyyyXYYY', 'R') == (False, 0, 0)
    assert elliptic('xyXyyy', 'R') == (True, 5, 0)   # wrap-around pinch t^-1 a^3 t
    print('selftest OK')

TESTS = [
    ('[x,y]', comm('x', 'y')),
    ('[x^2,y]', comm('xx', 'y')),
    ('[x,y^2]', comm('x', 'yy')),
    ('[x^3,y]', comm('xxx', 'y')),
    ('[x,y^3]', comm('x', 'yyy')),
    ('[x^2,y^2]', comm('xx', 'yy')),
    ('[x^2,y^3]', comm('xx', 'yyy')),
    ('[x,[x,y]]', comm('x', comm('x', 'y'))),
    ('[y,[x,y]]', comm('y', comm('x', 'y'))),
    ('[x,y][x,y]^x', fr(comm('x', 'y') + 'X' + comm('x', 'y') + 'x')),
    ('[x,y]^2 [x^2,y]', fr(comm('x', 'y') * 2 + comm('xx', 'y'))),
    ('[x,y^-1][x^-1,y]', fr(comm('x', 'Y') + comm('X', 'y'))),
    ('[[x,y],[x,y]^x] (F2\'\')', comm(comm('x', 'y'), fr('X' + comm('x', 'y') + 'x'))),
    ('[[x,y],[x,y]^y] (F2\'\')', comm(comm('x', 'y'), fr('Y' + comm('x', 'y') + 'y'))),
]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--selftest', action='store_true')
    ap.add_argument('--depth', type=int, default=4)
    ap.add_argument('--maxlen', type=int, default=40)
    a = ap.parse_args()
    selftest()
    if a.selftest: return
    print('# R | ev | elliptic hit (coordinate, a-exponent, automorphism word) | images searched')
    for name, R in TESTS:
        hits, n = search(R, a.depth, a.maxlen)
        if hits:
            w, coord, k, path = hits[0]
            print('%-28s %-8s HIT %s k=%s alpha=%s image=%s | %d' % (name, ev(R), coord, k, '.'.join(path) or 'id', w, n))
        else:
            print('%-28s %-8s none (depth %d, maxlen %d) | %d' % (name, ev(R), a.depth, a.maxlen, n))

if __name__ == '__main__':
    main()
