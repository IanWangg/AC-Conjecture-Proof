#!/usr/bin/env python3
"""round56_thick_dmverify.py -- Round 56, track thick.  Written for this round; shares no code with dm52
(experiments/round52_thick_dm.cpp) or with the Round 51-55 Python checkers (round51_thick_dmcheck.py,
round51_thick_lemmas.py, round54_thick_slide.py).  Only the witness FORMAT of dm52 is used as input data.

Independent verification that a dm52 witness (pairs / rot / t) is a genuine genus-3 Heegaard diagram with the
claimed reading, and that it is doubly minimal (DM).

Model.  P_alpha = sphere with six holes h = 0..5 (x, X, y, Y, z, Z).  A witness lists bands e (an unordered pair of
holes {PU[e], PV[e]} and a weight w_e); the cyclic order of band ends at each hole (rot) and the twists t_g.  A band
of weight w is w parallel arcs; at each hole the arc ends get positions 0..d_h-1 in the rotation order, and the j-th
arc of a band runs from position s_u + j at u to s_v + w - 1 - j at v (parallel arcs, positions counted in the
same rotational sense at both holes).  The point at position p of hole 2g is glued to position (t_g - p) mod d of
hole 2g+1 (an orientation-reversing gluing of the two boundary circles, which makes Sigma orientable).

Checks, per diagram (all own code):
  (P1) degrees d_{2g} = d_{2g+1};
  (P2) the arc system is a PLANE graph on the sphere: faces of the rotation system (phi = sigma o alpha) give
       V - E + F = 2 with the graph connected (so P_alpha is a 6-holed sphere and Sigma has genus 3);
  (P3) tracing the closed beta-curves through the gluing gives exactly three curves whose cyclic words are the three
       relators of the claimed reading (up to cyclic rotation and inversion of each word); the letter convention
       (arrival hole, or its inverse) is determined by the match and reported;
  (P4) the dual reading: alpha_g is read along positions 0..d-1 of hole 2g; the letter at a point is b_i^{+1} or
       b_i^{-1} according to the direction in which beta_i crosses alpha_g there;
  (P5) the dual Whitehead graph is connected (then Sigma - beta is connected, hence a 6-holed sphere, so beta is a
       complete meridian system: the witness is a Heegaard diagram);
  (P6) DM: both readings cyclically reduced (no loop), both Whitehead graphs connected without cut vertex, and no
       Whitehead automorphism of F_3 (own enumeration of all 96 type-II automorphisms) shortens either reading.
Output: one line per diagram, and a summary.
Usage: python3 -I -B round56_thick_dmverify.py [--cols c1,c2] < LIST   (default columns 2,3 of `dm52 --dtest --list`)
"""
import sys

LET = 'xXyYzZ'
PAIRS = [(a, b) for a in range(6) for b in range(a + 1, 6)]


def inv_letter(c):
    return c.swapcase()


def cyc_reduce(w):
    s = []
    for c in w:
        if s and s[-1] == inv_letter(c):
            s.pop()
        else:
            s.append(c)
    i, j = 0, len(s) - 1
    while i < j and s[i] == inv_letter(s[j]):
        i += 1
        j -= 1
    return ''.join(s[i:j + 1])


def inv_word(w):
    return ''.join(inv_letter(c) for c in reversed(w))


def cyc_equal(u, v):
    return len(u) == len(v) and (len(u) == 0 or u in v + v)


def cyc_equal_pm(u, v):
    return cyc_equal(u, v) or cyc_equal(inv_word(u), v)


def parse_witness(desc):
    f = dict(part.split('=', 1) for part in desc.split())
    bands = []
    for tok in f['pairs'].split('.'):
        p, w = tok.split(':')
        bands.append((PAIRS[int(p)][0], PAIRS[int(p)][1], int(w)))
    rot = [[int(t) for t in blk.split(',') if t != ''] for blk in f['rot'].split('|')]
    tw = [int(t) for t in f['t'].split(',')]
    return bands, rot, tw


def build(bands, rot):
    """explicit arcs: dict end -> end, ends are (hole, position); degrees"""
    deg = [0] * 6
    for (u, v, w) in bands:
        deg[u] += w
        deg[v] += w
    start = {}
    for h in range(6):
        pos = 0
        for dart in rot[h]:
            e, side = dart // 2, dart % 2
            hole = bands[e][side]
            if hole != h:
                raise ValueError('rotation lists a band end at the wrong hole')
            start[dart] = pos
            pos += bands[e][2]
        if pos != deg[h]:
            raise ValueError('rotation does not cover the degree of hole %d' % h)
    nb = sum(len(r) for r in rot)
    if nb != 2 * len(bands):
        raise ValueError('rotation does not list every band end exactly once')
    other = {}
    for e, (u, v, w) in enumerate(bands):
        for j in range(w):
            a = (u, start[2 * e] + j)
            b = (v, start[2 * e + 1] + w - 1 - j)
            if a in other or b in other:
                raise ValueError('position used twice')
            other[a] = b
            other[b] = a
    return other, deg


def plane_check(other, deg):
    """faces of the rotation system phi = sigma o alpha (sigma: next position at the hole)"""
    darts = list(other.keys())
    seen = set()
    F = 0
    for d0 in darts:
        if d0 in seen:
            continue
        F += 1
        d = d0
        while d not in seen:
            seen.add(d)
            h, p = other[d]
            d = (h, (p + 1) % deg[h])
    V = sum(1 for h in range(6) if deg[h] > 0)
    E = len(darts) // 2
    # connectivity of the hole graph
    adj = {h: set() for h in range(6) if deg[h] > 0}
    for (h, p), (h2, p2) in other.items():
        adj[h].add(h2)
    start = next(iter(adj))
    st, vis = [start], {start}
    while st:
        u = st.pop()
        for v in adj[u]:
            if v not in vis:
                vis.add(v)
                st.append(v)
    connected = len(vis) == len(adj)
    return V, E, F, connected


def trace_beta(other, deg, tw):
    """closed beta curves; each step: arc end (h, p) = arrival at hole h, then cross alpha to hole h^1 at the glued
    position, then follow the arc starting there.  Returns list of curves, each a list of (arrival hole, position)."""
    curves = []
    used = set()
    for d0 in sorted(other.keys()):
        if d0 in used:
            continue
        # walk: d0 is an arc end; we treat it as the START of an arc
        cur = []
        d = d0
        while True:
            if d in used:
                break
            used.add(d)
            arr = other[d]            # arrive at the other end of the arc
            used.add(arr)
            cur.append(arr)
            h, p = arr
            g = h // 2
            q = (tw[g] - p) % deg[h]
            d = (h ^ 1, q)            # leave from the partner hole at the glued position
        if d != d0:
            raise ValueError('beta trace did not close properly')
        curves.append(cur)
    return curves


def words_of(curves, conv):
    out = []
    for cur in curves:
        if conv == 0:
            out.append(''.join(LET[h] for (h, p) in cur))
        else:
            out.append(''.join(LET[h ^ 1] for (h, p) in cur))
    return out


def match_reading(curves, R):
    """find a convention and an assignment curve -> relator (with orientation) reproducing R"""
    for conv in (0, 1):
        ws = words_of(curves, conv)
        if len(ws) != len(R):
            continue
        assign = []
        ok = True
        usedc = set()
        for r in R:
            found = None
            for i, w in enumerate(ws):
                if i in usedc:
                    continue
                if cyc_equal(w, r):
                    found = (i, +1)
                    break
                if cyc_equal(inv_word(w), r):
                    found = (i, -1)
                    break
            if found is None:
                ok = False
                break
            usedc.add(found[0])
            assign.append(found)
        if ok:
            return conv, assign
    return None


def dual_reading(curves, deg, tw, conv, assign):
    """letter at each point of alpha_g (positions 0..d-1 of hole 2g): b_i^{+-1}"""
    # owner: arrival end (h, p) -> (relator index i, orientation sign of the curve relative to r_i)
    owner = {}
    for ri, (ci, sgn) in enumerate(assign):
        for (h, p) in curves[ci]:
            owner[(h, p)] = (ri, sgn)
    B = 'abc'
    dual = []
    for g in range(3):
        h = 2 * g
        w = []
        for p in range(deg[h]):
            # the point (h, p) ~ (h^1, tw - p); the curve through it arrives at exactly one of the two ends
            if (h, p) in owner:
                ri, sgn = owner[(h, p)]
                cross = +1          # arrival at hole 2g then crossing to 2g+1, in the traced orientation
            else:
                q = (tw[g] - p) % deg[h]
                ri, sgn = owner[(h ^ 1, q)]
                cross = -1
            s = cross * sgn
            w.append(B[ri] if s > 0 else B[ri].upper())
        dual.append(''.join(w))
    return dual


# ---------------------------------------------------------------- Whitehead graphs and minimality (own code)
def letters_of(R):
    s = set()
    for w in R:
        for c in w:
            s.add(c.lower())
    return sorted(s)


def wgraph(R):
    """multigraph: consecutive letters u v give the edge {u^-1, v} (convention irrelevant for cut vertices)"""
    E = []
    for w in R:
        n = len(w)
        for i in range(n):
            E.append((inv_letter(w[i]), w[(i + 1) % n]))
    return E


def conn_without(E, verts, skip):
    vs = [v for v in verts if v != skip]
    if not vs:
        return True
    adj = {v: set() for v in vs}
    for a, b in E:
        if a == skip or b == skip:
            continue
        adj[a].add(b)
        adj[b].add(a)
    st, vis = [vs[0]], {vs[0]}
    while st:
        u = st.pop()
        for v in adj[u]:
            if v not in vis:
                vis.add(v)
                st.append(v)
    return len(vis) == len(vs)


def graph_verdict(R):
    gens = letters_of(R)
    verts = [g for g in gens] + [g.upper() for g in gens]
    E = wgraph(R)
    if any(a == b for a, b in E):
        return 'LOOP'
    if not conn_without(E, verts, None):
        return 'DISCONNECTED'
    for v in verts:
        if not conn_without(E, verts, v):
            return 'CUTVERTEX'
    return None


def whitehead_autos(gens):
    """all type-II Whitehead automorphisms (A, a) of the free group on gens, as dicts letter -> word"""
    L = [g for g in gens] + [g.upper() for g in gens]
    out = []
    for a in L:
        rest = [c for c in L if c.lower() != a.lower()]
        n = len(rest)
        for mask in range(1 << n):
            A = {rest[i] for i in range(n) if mask >> i & 1}
            if not A:
                continue
            m = {}
            for g in gens:
                if g == a.lower():
                    m[g] = g
                    continue
                G = g.upper()
                img = g
                if g in A:
                    img = img + a
                if G in A:
                    img = inv_letter(a) + img
                m[g] = img
            for g in gens:
                m[g.upper()] = inv_word(m[g])
            out.append(m)
    return out


def apply_auto(m, w):
    return cyc_reduce(''.join(m[c] for c in w))


def is_minimal(R):
    gens = letters_of(R)
    L0 = sum(len(w) for w in R)
    for m in whitehead_autos(gens):
        if sum(len(apply_auto(m, w)) for w in R) < L0:
            return False
    return True


def verify(R, desc):
    bands, rot, tw = parse_witness(desc)
    other, deg = build(bands, rot)
    for g in range(3):
        if deg[2 * g] != deg[2 * g + 1]:
            return 'DEG_MISMATCH', None, None
    V, E, F, conn = plane_check(other, deg)
    if not conn:
        return 'GRAPH_DISCONNECTED', None, None
    if V - E + F != 2:
        return 'NOT_PLANAR(V-E+F=%d)' % (V - E + F), None, None
    curves = trace_beta(other, deg, tw)
    if len(curves) != 3:
        return 'BETA_CURVES=%d' % len(curves), None, None
    m = match_reading(curves, R)
    if m is None:
        return 'READING_MISMATCH', None, None
    conv, assign = m
    dual = dual_reading(curves, deg, tw, conv, assign)
    info = 'conv=%d V-E+F=%d F=%d' % (conv, V - E + F, F)
    # (P5) dual graph connected (complete meridian system)
    dverts = sorted(set(c for w in dual for c in w) | set(c.swapcase() for w in dual for c in w))
    if any(cyc_reduce(w) != w for w in dual):
        return 'DUAL_LOOP', dual, info
    gv = graph_verdict(dual)
    if gv == 'DISCONNECTED':
        return 'DUAL_DISCONNECTED(not a Heegaard diagram)', dual, info
    if any(cyc_reduce(w) != w for w in R):
        return 'READING_NOT_REDUCED', dual, info
    gr = graph_verdict(R)
    if gr is not None:
        return 'READING_' + gr, dual, info
    if gv is not None:
        return 'DUAL_' + gv, dual, info
    if not is_minimal(R):
        return 'READING_NOT_MINIMAL', dual, info
    if not is_minimal(dual):
        return 'DUAL_NOT_MINIMAL', dual, info
    return 'DM', dual, info


def main():
    cols = (1, 2)
    if '--cols' in sys.argv:
        c = sys.argv[sys.argv.index('--cols') + 1].split(',')
        cols = (int(c[0]) - 1, int(c[1]) - 1)
    only = None
    if '--only' in sys.argv:
        only = sys.argv[sys.argv.index('--only') + 1]
    cnt = {}
    for line in sys.stdin:
        if not line.strip() or line.startswith('#'):
            continue
        f = line.rstrip('\n').split('\t')
        if len(f) <= max(cols):
            continue
        if only is not None and only not in f:
            continue
        R = f[cols[0]].split(',')
        try:
            v, dual, info = verify(R, f[cols[1]])
        except (ValueError, KeyError) as e:
            v, dual, info = 'ERROR(%s)' % e, None, None
        cnt[v] = cnt.get(v, 0) + 1
        print(v, ','.join(R), ','.join(dual) if dual else '-', info or '-', sep='\t')
    for k in sorted(cnt):
        print('# %s %d' % (k, cnt[k]))


if __name__ == '__main__':
    main()
