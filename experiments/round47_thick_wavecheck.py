#!/usr/bin/env python3
"""Round 47 (track thick): independent check of waves in a genus-3 Heegaard diagram given by an embedding witness of
experiments/round47_thick_g3x.cpp (fields "pairs=p:w.p:w... rot=darts|darts|... t=tx,ty,tz", the format of the
Round 46 exact test).  Written for this round; no code shared with the C++ program.

The diagram: the six-holed sphere S = F cut along alpha (holes 0..5 = x, X, y, Y, z, Z), the beta-arcs (band of weight
w between holes u < v: position s_u + j at u joined to position s_v + w - 1 - j at v; positions counter-clockwise,
blocks in the rotation order), and the 1-handle of generator g gluing position p of hole 2g to position t_g - p of hole
2g + 1.  The script
  1. traces the beta curves and checks that they read the given words (as cyclic words up to inversion);
  2. computes the DOMAINS = faces of the arc system in S (both turning conventions are tried; the one with
     F = E - V + 2 faces is the planar one) as cyclic sequences of arcs and hole corners;
  3. reports DISTINGUISHED DOMAINS (Homma-Ochiai-Takahashi): two corners on the same hole (alpha side: same meridian,
     same side) or two arcs of the same beta curve traversed in the same direction (beta side).
A diagram is wave-free iff it has no distinguished domain.

Usage: python3 -I -B round47_thick_wavecheck.py < lines "w1,w2,w3<TAB>pairs=... rot=... t=..."
"""
import sys

PU, PV = [], []
for a in range(6):
    for b in range(a + 1, 6):
        PU.append(a)
        PV.append(b)
LET = 'xXyYzZ'


def inv_word(w):
    return [h ^ 1 for h in reversed(w)]


def least_rot(w):
    return min(tuple(w[i:] + w[:i]) for i in range(len(w)))


def canon(w):
    return min(least_rot(w), least_rot(inv_word(w)))


def analyse(words, desc):
    f = dict(part.split('=', 1) for part in desc.split())
    ep, wt = [], []
    for tok in f['pairs'].split('.'):
        p, w = tok.split(':')
        ep.append(int(p))
        wt.append(int(w))
    rot = [[int(t) for t in blk.split(',') if t != ''] for blk in f['rot'].split('|')]
    tw = [int(t) for t in f['t'].split(',')]
    E = len(ep)
    d = [0] * 6
    for e in range(E):
        d[PU[ep[e]]] += wt[e]
        d[PV[ep[e]]] += wt[e]
    start = {}
    for v in range(6):
        pos = 0
        for de in rot[v]:
            start[de] = pos
            pos += wt[de >> 1]
        assert pos == d[v], 'degree mismatch'
    other = {}        # (hole, pos) -> (hole, pos) along the arc; arc id
    arcid = {}
    aid = 0
    for e in range(E):
        u, v, w = PU[ep[e]], PV[ep[e]], wt[e]
        for j in range(w):
            a = (u, start[2 * e] + j)
            b = (v, start[2 * e + 1] + w - 1 - j)
            other[a] = b
            other[b] = a
            arcid[a] = arcid[b] = aid
            aid += 1
    L = aid
    # 1. trace curves: at (h, p) read letter h, pass the handle to (h ^ 1, t - p), follow the arc
    seen = set()
    curves = []
    for h in range(6):
        for p in range(d[h]):
            if (h, p) in seen:
                continue
            cw, darts = [], []
            ch, cp = h, p
            while True:
                seen.add((ch, cp))
                cw.append(ch)
                darts.append((ch, cp))
                g = ch >> 1
                q = (tw[g] - cp) % d[ch]
                ch, cp = other[(ch ^ 1, q)]
                if (ch, cp) == (h, p):
                    break
            curves.append((cw, darts))
    target = sorted(canon([LET.index(c) for c in w]) for w in words)
    got = {}
    for cw, darts in curves:
        got.setdefault(canon(cw), []).append((cw, darts))
    assert sorted(got.keys()) == target and all(len(v) == 2 for v in got.values()), 'traced curves differ from the words'
    # orientation: for curve i choose the traced cycle whose word is words[i] up to rotation; an arc is traversed by
    # that cycle from the dart (h, p) side: after reading letter at (h, p) the curve goes through the handle to
    # (h^1, t - p) and then along the arc starting there.
    arcdir = {}       # arc id -> (curve index, start endpoint of the arc in the curve's direction)
    for i, w in enumerate(words):
        wl = [LET.index(c) for c in w]
        for cw, darts in got[canon(wl)]:
            if least_rot(cw) == least_rot(wl):
                for (h, p) in darts:
                    g = h >> 1
                    q = (tw[g] - p) % d[h]
                    a0 = (h ^ 1, q)
                    arcdir[arcid[a0]] = (i, a0)
                break
    assert len(arcdir) == L, 'orientation assignment incomplete'
    # 2. faces: from an arc end a (hole h, pos p) go along the arc to b = (h', p'), then turn along hole h' to the
    # neighbouring position p' + s (s = +1 or -1) and continue along that arc
    best = None
    for s in (1, -1):
        used = set()
        faces = []
        for h in range(6):
            for p in range(d[h]):
                if ((h, p), 'out') in used:
                    continue
                face = []
                cur = (h, p)
                while ((cur, 'out') not in used):
                    used.add((cur, 'out'))
                    b = other[cur]
                    face.append(('arc', arcid[cur], cur, b))
                    hh, pp = b
                    nxt = (hh, (pp + s) % d[hh])
                    face.append(('corner', hh, pp, nxt[1]))
                    cur = nxt
                faces.append(face)
        if len(faces) == L - 6 + 2:
            best = (s, faces)
    assert best is not None, 'no planar face structure found'
    s, faces = best
    alpha_dist = beta_dist = 0
    for face in faces:
        holes = [x[1] for x in face if x[0] == 'corner']
        if len(holes) != len(set(holes)):
            alpha_dist += 1
        dirs = {}
        bad = False
        for x in face:
            if x[0] != 'arc':
                continue
            i, a0 = arcdir[x[1]]
            fwd = (x[2] == a0)
            if (i, fwd) in dirs:
                bad = True
            dirs[(i, fwd)] = 1
        if bad:
            beta_dist += 1
    return {'arcs': L, 'faces': len(faces), 'turn': s, 'alpha_distinguished': alpha_dist,
            'beta_distinguished': beta_dist, 'two_edge_domains': sum(1 for fc in faces if len(fc) == 4)}


def main():
    n = nfree = 0
    for line in sys.stdin:
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        tr, desc = line.split('\t', 1)
        words = tr.split(',')
        r = analyse(words, desc)
        n += 1
        free = r['alpha_distinguished'] == 0 and r['beta_distinguished'] == 0
        nfree += free
        print(tr, r, 'WAVE_FREE' if free else 'HAS_WAVE', flush=True)
    print('diagrams', n, 'wave_free', nfree)


if __name__ == '__main__':
    main()
