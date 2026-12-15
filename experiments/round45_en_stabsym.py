#!/usr/bin/env python3
"""Round 45, track en: the family-test elements of the E(n) closure are constant in n (research/round-45-en.md, section 3.3).

Round 44 (Theorem U, input (c)) ARGUED that the family-test elements g = F mu(tau) F^-1 (tau in Stab(W), F the component frame)
do not depend on n.  Here this is computed for every n >= N0 at once:
  (A) class words: no two of the symbolic class words (run lengths a*n + c, from the closure signature at n0) coincide as cyclic
      words up to inversion at ANY integer n >= N0 (exact: an alignment of two different run sequences can only coincide at the
      n solving the run-length equations), so for every n the closure has one component per class (no cross-component triple);
  (B) for every non-torus class W: the minimal Whitehead level graph (vertices: the words of the level, B.canon; edges: the
      Whitehead maps of change 0 on the region and the 8 signed letter permutations), computed symbolically (round44_en_famsym:
      signs, apply_wh; every comparison uniform on n >= N0), no two vertices coinciding at any n >= N0 (same exact test);
      by McCool's theorem (external: J. McCool, J. Algebra 35 (1975); for F_2 with IA(F_2) = Inn(F_2)) mu(Stab W) is generated
      by the loop elements  path(v)^-1 e path(u)  (u -e-> v), whose matrices are products of the constant matrices of the
      elementary maps, hence the same for every n;
  (C) the group mu(Stab W) (closure of the loop matrices), the triples (component, component, tau) and g = F mu(tau) F^-1 with F
      the component frame of the signature (constant D-coset, Round 44 spawnsym); g must lie in D for every tau.
Second check (independent, concrete; no run calculus): the level graph of the specialised class word at n = 15, 16, 17 (and the
listed n), own Whitehead maps on strings, own loop matrices and group closure; the groups must coincide with (B), and the total
number of triples must be the C++ closure's 1,927.
usage: python3 -B experiments/round45_en_stabsym.py SIGDIR n0 N0 [n1,n2,...]
"""
import sys
import time
from collections import Counter, defaultdict

sys.path.insert(0, '/home/user/ac-conjecture-proof/experiments')
import round44_en_famsym as F          # noqa: E402

B = F.B
INVL = B.INVL
REFC = "-2,1,-3,1;-2,1,-3,2;-1,0,-3,1;-1,0,0,-1;-1,1,-3,2;-1,1,0,1;1,-1,0,-1;1,-1,3,-2;1,0,0,1;1,0,3,-1;2,-1,3,-2;2,-1,3,-1"
DSET = set(tuple(int(x) for x in m.split(',')) for m in REFC.split(';'))


def mmul(a, b):
    return (a[0] * b[0] + a[1] * b[2], a[0] * b[1] + a[1] * b[3], a[2] * b[0] + a[3] * b[2], a[2] * b[1] + a[3] * b[3])


def minv(a):
    d = a[0] * a[3] - a[1] * a[2]
    assert d in (1, -1)
    return (a[3] * d, -a[1] * d, -a[2] * d, a[0] * d)


I2 = (1, 0, 0, 1)


def inD(m):
    return m in DSET or tuple(-v for v in m) in DSET


def ab(w):
    return (w.count('x') - w.count('X'), w.count('y') - w.count('Y'))


def mat_of(img):
    """mu of the automorphism x -> img['x'], y -> img['y'] (columns: abelianised images)"""
    ax, ay = ab(img['x']), ab(img['y'])
    return (ax[0], ay[0], ax[1], ay[1])


def wh_img(a, kind):
    b = 'y' if a in 'xX' else 'x'
    img = {'x': 'x', 'y': 'y'}
    img[b] = (b + a) if kind == 0 else (INVL[a] + b)
    return img


SPS = []
for sw in (0, 1):
    for ex in (0, 1):
        for ey in (0, 1):
            ix = 'y' if sw else 'x'
            iy = 'x' if sw else 'y'
            if ex:
                ix = INVL[ix]
            if ey:
                iy = INVL[iy]
            SPS.append({'x': ix, 'X': INVL[ix], 'y': iy, 'Y': INVL[iy]})


# ------------------------------------------------------------------ exact coincidence of symbolic cyclic words at integers n >= N0
def inv_runs(r):
    return [(INVL[c], l) for c, l in reversed(r)]


def coincide_ns(u, v, N0):
    """set of integers n >= N0 at which the cyclic words u, v (run lists, lengths (a, 0, c)) are equal up to rotation and
    inversion; 'all' if identical as symbolic words"""
    if len(u) != len(v):
        return set()
    out = set()
    m = len(u)
    for vv in (v, inv_runs(v)):
        for s in range(m):
            ok, ns = True, None
            for i in range(m):
                c1, l1 = u[i]
                c2, l2 = vv[(i + s) % m]
                if c1 != c2:
                    ok = False
                    break
                da, dc = l1[0] - l2[0], l1[2] - l2[2]
                assert l1[1] == 0 and l2[1] == 0
                if da == 0:
                    if dc != 0:
                        ok = False
                        break
                    continue
                if (-dc) % da != 0:
                    ok = False
                    break
                n = -dc // da
                if n < N0 or (ns is not None and ns != n):
                    ok = False
                    break
                ns = n
            if ok:
                if ns is None:
                    return 'all'
                out.add(ns)
    return out


def letter_necklace(r):
    s = ''.join(c for c, l in r)
    si = ''.join(INVL[c] for c in reversed(s))
    m = len(s)
    return min(min(s[i:] + s[:i] for i in range(m)), min(si[i:] + si[:i] for i in range(m)))


# ------------------------------------------------------------------ symbolic level graph with loop matrices
def sym_level_graph(w, cap=400):
    start = list(B.canon(list(w)))
    key0 = B.canon(start)
    idx = {key0: 0}
    verts = [start]
    pmat = [I2]                      # mu(path(v)): automorphism taking W (= start) to the vertex word
    loops = []
    q = [0]
    while q:
        ui = q.pop()
        u = verts[ui]
        sg = F.signs(u)
        if any(x is None for x in sg):
            raise B.NonUniform('level: non-uniform Whitehead change')
        if any(x == -1 for x in sg):
            raise B.NonUniform('level: word not minimal')
        edges = []
        for k, x in enumerate(sg):
            if x == 0:
                a, kind = F.WH_ORDER[k]
                r = F.apply_wh(u, a, kind)
                if r is None:
                    raise B.NonUniform('level: change-0 map not applicable symbolically')
                edges.append((r, mat_of(wh_img(a, kind))))
        for pm in SPS:
            edges.append(([(pm[c], l) for c, l in u], mat_of({'x': pm['x'], 'y': pm['y']})))
        for r, me in edges:
            k = B.canon(r)
            mnew = mmul(me, pmat[ui])
            if k in idx:
                vi = idx[k]
                loops.append(mmul(minv(pmat[vi]), mnew))
            else:
                idx[k] = len(verts)
                verts.append(list(k))
                pmat.append(mnew)
                q.append(len(verts) - 1)
                if len(verts) > cap:
                    raise B.NonUniform('level too large')
    return verts, loops


def group_closure(gens, cap=200):
    el = [I2]
    seen = {I2}
    i = 0
    while i < len(el):
        for g in gens:
            m = mmul(g, el[i])
            if m not in seen:
                seen.add(m)
                el.append(m)
                if len(el) > cap:
                    return None
        i += 1
    return el


# ------------------------------------------------------------------ concrete (independent) level graph on strings
CINV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def cred(s):
    st = []
    for c in s:
        if st and st[-1] == CINV[c]:
            st.pop()
        else:
            st.append(c)
    i, j = 0, len(st)
    while j - i >= 2 and st[i] == CINV[st[j - 1]]:
        i += 1
        j -= 1
    return ''.join(st[i:j])


def csub(img, s):
    out = []
    for c in s:
        if c in 'xy':
            out.append(img[c])
        else:
            out.append(''.join(CINV[d] for d in reversed(img[CINV[c]])))
    return cred(''.join(out))


def ccanon(w):
    wi = ''.join(CINV[c] for c in reversed(w))
    m = len(w)
    return min(min(w[i:] + w[:i] for i in range(m)), min(wi[i:] + wi[:i] for i in range(m)))


CELEM = [(wh_img(a, kind), mat_of(wh_img(a, kind))) for a in 'xXyY' for kind in (0, 1)]
CELEM += [({'x': pm['x'], 'y': pm['y']}, mat_of({'x': pm['x'], 'y': pm['y']})) for pm in SPS]


def conc_stab(w):
    w = cred(w)
    L0 = len(w)
    for img, _ in CELEM:                   # must be minimal
        if len(csub(img, w)) < L0:
            return None, 'not minimal'
    k0 = ccanon(w)
    idx = {k0: 0}
    words, pm = [w], [I2]
    gens = []
    i = 0
    while i < len(words):
        u = words[i]
        for img, me in CELEM:
            r = csub(img, u)
            if len(r) != L0:
                continue
            k = ccanon(r)
            mn = mmul(me, pm[i])
            if k in idx:
                gens.append(mmul(minv(pm[idx[k]]), mn))
            else:
                idx[k] = len(words)
                words.append(r)
                pm.append(mn)
        i += 1
    return group_closure(gens), len(words)


def main():
    sigdir, n0, N0 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    nlist = [int(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else []
    F.setup(N0, 0)
    t0 = time.time()
    comps = []
    for ln in open('%s/sig_en%d_und.txt' % (sigdir, n0)):
        if ln.startswith('C '):
            f = ln.split()
            comps.append((int(f[1]), f[2], f[3], tuple(int(x) for x in f[9].split(','))))
    syms = [(i, W, F.parse_any(W, n0), Fm) for i, W, mw, Fm in comps]
    st = Counter()
    # (A) class-word coincidences at integer n >= N0
    byneck = defaultdict(list)
    for i, W, Wr, Fm in syms:
        byneck[(letter_necklace(Wr), len(Wr))].append((i, Wr))
    coinc = []
    for key, lst in byneck.items():
        for a in range(len(lst)):
            for b in range(a + 1, len(lst)):
                ns = coincide_ns(lst[a][1], lst[b][1], N0)
                if ns == 'all':
                    coinc.append((lst[a][0], lst[b][0], 'IDENTICAL'))
                elif ns:
                    coinc.append((lst[a][0], lst[b][0], sorted(ns)))
    print('# (A) symbolic class words: %d; pairs with the same letter necklace: %d; pairs coinciding at some n >= %d: %d %s'
          % (len(syms), sum(len(l) * (len(l) - 1) // 2 for l in byneck.values()), N0, len(coinc), coinc[:10]))
    # (B), (C)
    groups = {}
    ntri = 0
    gout = Counter()
    sizes = Counter()
    lvcoinc = 0
    for i, W, Wr, Fm in syms:
        if len(Wr) <= 2:
            st['torus classes (exact keys, not tested here)'] += 1
            continue
        verts, loops = sym_level_graph(Wr)
        for a in range(len(verts)):
            for b in range(a + 1, len(verts)):
                if coincide_ns(verts[a], verts[b], N0):
                    lvcoinc += 1
        G = group_closure(set(loops))
        if G is None:
            st['STAB LARGE'] += 1
            continue
        groups[i] = sorted(G)
        sizes[(len(verts), len(G))] += 1
        ntri += len(G)
        for h in G:
            g = mmul(mmul(Fm, h), minv(Fm))
            gout['g in D' if inD(g) else 'G OUTSIDE D'] += 1
        st['non-torus classes'] += 1
    print('# (B) non-torus classes: %d; (level size, |mu Stab W|) counts: %s; level vertices coinciding at some n >= %d: %d'
          % (st['non-torus classes'], sorted(sizes.items()), N0, lvcoinc))
    print('# (C) triples (component, component, tau) over the non-torus classes: %d; %s' % (ntri, dict(gout)))
    print('#     non-trivial stabilisers: %s' % sorted((comps[i][1][:60], g) for i, g in groups.items() if len(g) > 1)[:12])
    print('# %s; %.1fs' % (dict(st), time.time() - t0))
    # second check, concrete
    for n in nlist:
        t1 = time.time()
        bad = 0
        tot = 0
        lvl = Counter()
        for i, W, Wr, Fm in syms:
            if len(Wr) <= 2:
                continue
            G, nl = conc_stab(B.spec(Wr, n))
            if G is None:
                bad += 1
                continue
            tot += len(G)
            lvl[nl] += 1
            if sorted(G) != groups.get(i):
                bad += 1
        print('# concrete n = %d: classes with a different mu(Stab W): %d; triples %d (+ torus classes); level sizes %s; %.1fs'
              % (n, bad, tot, dict(lvl), time.time() - t1))


if __name__ == '__main__':
    main()
