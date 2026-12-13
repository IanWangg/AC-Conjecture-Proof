#!/usr/bin/env python3
"""Round 26, track families: independent second implementation of the torus skeleton.

Re-derives, with the Round 24 Python tools (experiments/round24_chirality_tools.py: words,
automorphisms as image pairs, Whitehead reduction, torus recognition, the exact conjugacy invariant
in <x,y | x^P y^Q>), and with its own enumeration of torus words, the torus skeleton computed by
experiments/round26_families_skeleton.cpp, and compares:
  * the number of torus words per type and in total (enumeration),
  * the families (type and conjugacy invariant of the C++ representative, recomputed here),
  * the frames: for every family the C++ frame must lie in G_U * Phi_py * Stab(W0) (mod +-I),
    where Phi_py is the frame found here and Stab(W0) = {+-I, +-beta_n} (T(2,n)) or {+-I},
  * the frame comparisons and hidden reflections outside the reference group.

Usage: python3 round26_families_skelcheck.py --source w1,w2 --Lt N --ref d6|G12|G325|none|"a,b,c,d;..."
                                            [--edges FILE (C++ --edges output)] [--out FILE (C++ stdout)]
"""
import sys
import argparse
from collections import deque, defaultdict
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import round24_chirality_tools as T  # noqa: E402

REFS = {
    'd6': [((-1, 0), (0, -1)), ((-1, 0), (-1, 1)), ((-1, 3), (0, 1))],
    'G12': [((1, -1), (0, -1)), ((-1, 0), (-3, 1))],
    'G325': [((-1, 0), (-1, 1)), ((-1, 0), (0, -1)), ((1, 0), (1, -1)), ((-1, 1), (0, 1))],
    'none': [],
}


def neg(M):
    return tuple(tuple(-e for e in r) for r in M)


def pm(M):
    """normalise modulo +-I"""
    flat = [M[0][0], M[0][1], M[1][0], M[1][1]]
    f = next(e for e in flat if e != 0)
    return M if f > 0 else neg(M)


def parse_ref(s):
    if s in REFS:
        gens = REFS[s]
    else:
        gens = []
        for part in s.split(';'):
            a, b, c, d = map(int, part.split(','))
            gens.append(((a, b), (c, d)))
    G = T.closure(gens + [((-1, 0), (0, -1))], limit=200) if gens else {((1, 0), (0, 1)), ((-1, 0), (0, -1))}
    return {pm(g) for g in G}


def enumerate_orbit(start, Lt):
    """all cyclic words (canonical up to rotation/inversion) of length <= Lt in the Aut-orbit of start"""
    gens = T.WH + T.PERMS
    c0 = T.canon_cyc(T.cred(start))
    seen = {c0}
    q = deque([c0])
    while q:
        w = q.popleft()
        for g in gens:
            v = T.cred(T.apply(g, w))
            if 0 < len(v) <= Lt:
                c = T.canon_cyc(v)
                if c not in seen:
                    seen.add(c)
                    q.append(c)
    return sorted(seen, key=lambda w: (len(w), T.key_word(w)))


def is_primitive(w):
    r, _ = T.wh_min_word(w)
    return len(r) == 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--source', required=True)
    ap.add_argument('--Lt', type=int, required=True)
    ap.add_argument('--ref', default='none')
    ap.add_argument('--edges')
    ap.add_argument('--maxfam', type=int, default=2000)
    a = ap.parse_args()
    G = parse_ref(a.ref)
    r1, r2 = a.source.split(',')
    Lt = a.Lt
    # 1. torus words
    words = []   # (word, P, Q) ; primitive: P=1, Q=0
    counts = {}
    prim = enumerate_orbit('x', Lt)
    words += [(w, 1, 0) for w in prim]
    for S in range(5, Lt + 1):
        for Q in range(2, S):
            P = S - Q
            if not (P > Q) or __import__('math').gcd(P, Q) != 1:
                continue
            ws = enumerate_orbit('x' * P + 'y' * Q, Lt)
            counts[(P, Q)] = len(ws)
            words += [(w, P, Q) for w in ws]
    print('# python: primitive words %d, torus types %d, words total %d' % (len(prim), len(counts), len(words)))
    print('# python words per type: ' + ' '.join('T(%d,%d):%d' % (Q, P, n) for (P, Q), n in sorted(counts.items(), key=lambda kv: (kv[0][0] + kv[0][1], kv[0][1]))[:40]))
    # 2. families
    index = {}

    def get_index(P, Q):
        if (P, Q) not in index:
            d = defaultdict(list)
            for i, (w, _, _) in enumerate(words):
                d[T.torus_invariant(w, P, Q)].append(i)
            index[(P, Q)] = d
        return index[(P, Q)]

    fams = []      # dicts: P, Q, inv, rep, Phi
    famidx = {}
    stats = dict(edges=0, prim=0, comp=0, comp_out=0, hid=0, hid_out=0)
    outmats = set()

    def add_family(P, Q, rep, Phi):
        key = (P, Q, T.torus_invariant(rep, P, Q))
        if key in famidx:
            stats['comp'] += 1
            h = T.mmul(Phi, T.minv(fams[famidx[key]]['Phi']))
            if pm(h) not in G:
                stats['comp_out'] += 1
                outmats.add(pm(h))
            return famidx[key]
        if len(fams) >= a.maxfam:
            return -1
        famidx[key] = len(fams)
        fams.append(dict(P=P, Q=Q, inv=key[2], rep=rep, Phi=Phi))
        if Q == 2 and P % 2 == 1:
            stats['hid'] += 1
            beta = ((1, -P), (0, -1))
            hr = T.mmul(T.mmul(Phi, beta), T.minv(Phi))
            if pm(hr) not in G:
                stats['hid_out'] += 1
                outmats.add(('hid', pm(hr)))
        return famidx[key]

    for (r, s) in ((r1, r2), (r2, r1)):
        tt = T.torus_type(r)
        if tt is None:
            print('# python: source relator %s not of torus type' % r)
            continue
        P, Q, thinv = tt
        rep = T.cred(T.apply(thinv, s))
        Phi = T.minv(T.matrix(thinv))
        fid = add_family(P, Q, rep, Phi)
        print('# python: source relator %s T(%d,%d) family %d frame %s' % (r, Q, P, fid, Phi))
    fi = 0
    while fi < len(fams):
        F = fams[fi]
        P, Q = F['P'], F['Q']
        std = 'x' * P + 'y' * Q
        for wi in get_index(P, Q).get(F['inv'], []):
            v, P2, Q2 = words[wi]
            stats['edges'] += 1
            if P2 == 1:
                stats['prim'] += 1
                print('PRIMITIVE PARTNER family %d word %s' % (fi, v))
                continue
            tt = T.torus_type(v)
            assert tt is not None and (tt[0], tt[1]) == (P2, Q2), (v, tt, P2, Q2)
            thinv = tt[2]
            rep = T.cred(T.apply(thinv, std))
            Phi = T.mmul(F['Phi'], T.minv(T.matrix(thinv)))
            add_family(P2, Q2, rep, Phi)
        fi += 1
    print('# python: families %d, edges %d, primitive partners %d, comparisons %d (outside ref %d), hidden reflections %d (outside ref %d)'
          % (len(fams), stats['edges'], stats['prim'], stats['comp'], stats['comp_out'], stats['hid'], stats['hid_out']))
    bytype = defaultdict(int)
    for f in fams:
        bytype[(f['P'], f['Q'])] += 1
    print('# python families by type: ' + ' '.join('T(%d,%d):%d' % (Q, P, n) for (P, Q), n in sorted(bytype.items(), key=lambda kv: (kv[0][1], kv[0][0]))))
    for m in sorted(outmats, key=repr)[:20]:
        print('# python outside ref: %s' % (m,))
    # 3. comparison with the C++ families
    if a.edges:
        cpp = []
        for line in open(a.edges):
            if line.startswith('FAMREP'):
                _, i, P, Q, rep, M = line.split()
                m = list(map(int, M.split(',')))
                cpp.append((int(i), int(P), int(Q), rep, ((m[0], m[1]), (m[2], m[3]))))
        ok = bad = 0
        for (i, P, Q, rep, Phi) in cpp:
            key = (P, Q, T.torus_invariant(rep, P, Q))
            if key not in famidx:
                print('MISMATCH: C++ family %d T(%d,%d) not found by python' % (i, Q, P))
                bad += 1
                continue
            Fp = fams[famidx[key]]
            stab = [((1, 0), (0, 1))] + ([((1, -P), (0, -1))] if Q == 2 and P % 2 == 1 else [])
            allowed = set()
            for g in G:
                for st in stab:
                    allowed.add(pm(T.mmul(T.mmul(g, Fp['Phi']), st)))
            if pm(Phi) in allowed:
                ok += 1
            else:
                print('FRAME MISMATCH family %d T(%d,%d): C++ %s python %s' % (i, Q, P, Phi, Fp['Phi']))
                bad += 1
        print('# comparison with C++: %d families agree (type, invariant, frame modulo G_U and Stab), %d mismatches; C++ families %d, python families %d'
              % (ok, bad, len(cpp), len(fams)))


if __name__ == '__main__':
    main()
