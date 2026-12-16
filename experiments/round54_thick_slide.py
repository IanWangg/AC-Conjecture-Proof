#!/usr/bin/env python3
"""round54_thick_slide.py -- Round 54, track thick.  Written for this round.

Diagram-level realisation of level Whitehead moves of doubly minimal (DM) genus-3 diagrams (Conjecture S_2,
research/round-54-thick.md section 3).

Conventions (as in round51_thick_dmcheck.py): the alpha-cut sphere P has six holes x, X, y, Y, z, Z (hole 2g = the
g-side, 2g+1 the G-side of alpha_g); the beta-arcs are the edges of the Whitehead graph G(R0) of the reading R0 (an arc
of beta_i from letter w[k] to letter w[k+1] joins the holes inv(w[k]) and w[k+1]).  A Whitehead automorphism (A, a)
(c -> c a if c in A, c -> a^-1 c if c^-1 in A) changes the reading by delta = cut(S) - deg(a), S = inv(A u {a})
(Round 51 section 3.1), and is realised geometrically by REPLACING alpha_a by a simple closed curve c in P that
separates the holes S from the holes S^c (a in one side, a^-1 in the other) and meets beta in cut(S) points: c bounds
a disc in the 3-ball H_alpha cut along the alpha-discs, which is a meridian disc of H_alpha that can replace the disc
of alpha_a (alpha_a is slid over the alpha_b with b or b^-1 in A).  The new diagram D' = (alpha with alpha_a -> c,
beta) has reading phi(R0) of the same length when delta = 0.

Such a curve exists in EVERY plane embedding of G(R0) when the cut delta(S) is a BOND (G[S] and G[S^c] connected,
G connected): the dual of a bond of a connected plane graph is a simple cycle of the dual graph (standard).  The
script also checks this on the actual embedding of the DM diagram: it builds the faces of the embedded graph from
the witness (pairs / rot / t; every band of weight w is w parallel arcs) and verifies that the dual edges of the
arcs of delta(S) form ONE simple cycle of the dual graph (then a simple closed curve crossing exactly these arcs once
each exists, i.e. the slide is a slide of this diagram).

Input: a `dm52 --dtest --list` file (columns: tag, reading, witness, verdict, ..., dual reading).
For every DUALMIN diagram and every level Whitehead automorphism of its reading: S, cut(S), deg(a), bond (graph),
dual cycle on the embedding (yes / no), the neighbour reading (up to signed permutation) and the verdicts of all
listed diagrams of the neighbour (from the same file).
Usage: python3 -I -B round54_thick_slide.py LIST [LIST2 ...]
"""
import importlib.util
import itertools
import os
import sys

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('shapes', os.path.join(here, 'round52_thick_shapes.py'))
sh = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sh)

LET = 'xXyYzZ'
PU, PV = [], []
for _a in range(6):
    for _b in range(_a + 1, 6):
        PU.append(_a)
        PV.append(_b)


def signed_perms():
    out = []
    for p in itertools.permutations('xyz'):
        for s in itertools.product((False, True), repeat=3):
            m = {}
            for g, h, f in zip('xyz', p, s):
                m[g] = h.upper() if f else h
                m[g.upper()] = h if f else h.upper()
            out.append(m)
    return out


SP = signed_perms()


def canon_sp(R):
    return min(sh.canon([''.join(m[c] for c in w) for w in R]) for m in SP)


def wgraph(R):
    """edge multiset of the Whitehead graph: arc from inv(w[k]) to w[k+1]"""
    E = []
    for w in R:
        n = len(w)
        for k in range(n):
            E.append((LET.index(w[k].swapcase()), LET.index(w[(k + 1) % n])))
    return E


def connected(vs, E):
    vs = set(vs)
    if not vs:
        return True
    adj = {v: set() for v in vs}
    for a, b in E:
        if a in vs and b in vs:
            adj[a].add(b)
            adj[b].add(a)
    st = [next(iter(vs))]
    seen = set(st)
    while st:
        u = st.pop()
        for v in adj[u]:
            if v not in seen:
                seen.add(v)
                st.append(v)
    return seen == vs


def embedded_arcs(desc):
    """the plane embedding of the witness: list of arcs (hole, pos) -- (hole, pos), and per hole the cyclic order of
    the arc ends (positions 0..d-1 in the rotation order)"""
    f = dict(part.split('=', 1) for part in desc.split())
    ep, wt = [], []
    for tok in f['pairs'].split('.'):
        p, w = tok.split(':')
        ep.append(int(p))
        wt.append(int(w))
    rot = [[int(t) for t in blk.split(',') if t != ''] for blk in f['rot'].split('|')]
    d = [0] * 6
    for e in range(len(ep)):
        d[PU[ep[e]]] += wt[e]
        d[PV[ep[e]]] += wt[e]
    start = {}
    for v in range(6):
        pos = 0
        for de in rot[v]:
            start[de] = pos
            pos += wt[de >> 1]
    arcs = []
    for e in range(len(ep)):
        u, v, w = PU[ep[e]], PV[ep[e]], wt[e]
        for j in range(w):
            arcs.append(((u, start[2 * e] + j), (v, start[2 * e + 1] + w - 1 - j)))
    return arcs, d


def faces(arcs, d):
    """faces of the plane graph (holes as vertices of degree d[h], arc ends in rotation order).  A face is traced by
    the usual rule: arrive at hole h at end position p, leave along the arc at position p+1 (mod d[h]).  Returns the
    list of faces, each a list of arc indices (with the hole side), and for every arc the two faces it borders."""
    end = {}
    for i, (a, b) in enumerate(arcs):
        end[a] = (i, b)
        end[b] = (i, a)
    used = set()
    F = []
    side = {}
    for i, (a, b) in enumerate(arcs):
        for start_ in (a, b):
            if start_ in used:
                continue
            face = []
            cur = start_
            while cur not in used:
                used.add(cur)
                ai, other = end[cur]
                face.append(ai)
                side.setdefault(ai, []).append(len(F))
                h, p = other
                cur = (h, (p + 1) % d[h])
            F.append(face)
    return F, side


def dual_cycle_ok(arcs, d, S):
    """the arcs with exactly one end in S; True iff their dual edges form one simple cycle in the dual graph"""
    F, side = faces(arcs, d)
    cut = [i for i, (a, b) in enumerate(arcs) if (a[0] in S) != (b[0] in S)]
    if not cut:
        return False, 0
    deg = {}
    adj = {}
    for i in cut:
        f1, f2 = side[i]
        if f1 == f2:
            return False, len(cut)
        for f, g in ((f1, f2), (f2, f1)):
            deg[f] = deg.get(f, 0) + 1
            adj.setdefault(f, []).append(g)
    if any(v != 2 for v in deg.values()):
        return False, len(cut)
    # connected?
    st = [next(iter(adj))]
    seen = set(st)
    while st:
        u = st.pop()
        for v in adj[u]:
            if v not in seen:
                seen.add(v)
                st.append(v)
    return len(seen) == len(adj), len(cut)


def trace_full(words, desc):
    """as round51_thick_dmcheck.trace: returns (owner, arrive, dual) where owner[(h, p)] = i for the arrival darts
    of beta_i (read in the orientation of words[i]) and dual = the dual reading (alpha_g read along hole 2g)"""
    arcs, d = embedded_arcs(desc)
    f = dict(part.split('=', 1) for part in desc.split())
    tw = [int(t) for t in f['t'].split(',')]
    other = {}
    for a, b in arcs:
        other[a] = b
        other[b] = a
    seen, cycles = set(), []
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
                q = (tw[ch >> 1] - cp) % d[ch]
                ch, cp = other[(ch ^ 1, q)]
                if (ch, cp) == (h, p):
                    break
            cycles.append((cw, darts))

    def least_rot(w):
        return min(tuple(w[i:] + w[:i]) for i in range(len(w)))
    owner = {}
    for i, w in enumerate(words):
        wl = [LET.index(c) for c in w]
        for cw, darts in cycles:
            if len(cw) == len(wl) and least_rot(cw) == least_rot(wl) and not any(x in owner for x in darts):
                for x in darts:
                    owner[x] = i
                break
        else:
            raise ValueError('curve %d not traced' % i)
    dual = []
    for g in range(3):
        dw = []
        for p in range(d[2 * g]):
            if (2 * g, p) in owner:
                dw.append('xyz'[owner[(2 * g, p)]])
            else:
                q = (tw[g] - p) % d[2 * g]
                dw.append('XYZ'[owner[(2 * g + 1, q)]])
        dual.append(''.join(dw))
    return arcs, d, owner, dual


def faces_from(arcs, d):
    """for every arc i: the face traced starting from end 0 (fa[i][0]) and from end 1 (fa[i][1]); the face traced
    from an end e contains the arc traversed from e to the other end"""
    end = {}
    for i, (a, b) in enumerate(arcs):
        end[a] = (i, 0, b)
        end[b] = (i, 1, a)
    used, fa, nf = set(), {}, 0
    for i, (a, b) in enumerate(arcs):
        for st in (a, b):
            if st in used:
                continue
            cur = st
            while cur not in used:
                used.add(cur)
                ai, k, other = end[cur]
                fa.setdefault(ai, [None, None])[k] = nf
                h, p = other
                cur = (h, (p + 1) % d[h])
            nf += 1
    return fa, nf


def dual_cycle_order(arcs, d, S, flip=False):
    """the arcs of delta(S) in the cyclic order of the dual cycle, traversed in a canonical direction: across every
    cut arc from the face traced from its S^c-end to the face traced from its S-end (flip=True: the other
    direction); None if the dual edges do not form one simple cycle"""
    fa, nf = faces_from(arcs, d)
    cut = [i for i, (a, b) in enumerate(arcs) if (a[0] in S) != (b[0] in S)]
    if not cut:
        return None
    step = {}
    for i in cut:
        k_s = 0 if arcs[i][0][0] in S else 1
        f_to, f_from = fa[i][k_s], fa[i][1 - k_s]
        if flip:
            f_to, f_from = f_from, f_to
        if f_to == f_from or f_from in step:
            return None
        step[f_from] = (i, f_to)
    order, f = [], step[next(iter(step))][1]
    f0 = f
    while True:
        if f not in step:
            return None
        i, f = step[f]
        order.append(i)
        if f == f0:
            break
        if len(order) > len(cut):
            return None
    return order if len(order) == len(cut) else None


def slid_diagram(words, desc, a, S, flip=False):
    """replace alpha_a by the curve c of the dual cycle of delta(S): returns (new reading, new dual reading) read off
    the embedding (c crosses the arcs of delta(S) once each, in dual-cycle order; beta_i crosses c with letter
    a (A) when it goes from the S side to the S^c side (from the S^c side))"""
    arcs, d, owner, dual = trace_full(words, desc)
    order = dual_cycle_order(arcs, d, S, flip)
    if order is None:
        return None
    g = 'xyz'.index(a.lower())
    # orientation of every arc: departure end -> arrival end (arrival = dart in owner)
    dirn = {}
    for k, (e1, e2) in enumerate(arcs):
        if e2 in owner:
            dirn[k] = (e1, e2, owner[e2])
        else:
            dirn[k] = (e2, e1, owner[e1])
    cword = ''.join(('xyz' if dirn[k][0][0] in S else 'XYZ')[dirn[k][2]] for k in order)
    newdual = list(dual)
    newdual[g] = cword
    # new reading: walk every beta_i; drop the letters of alpha_a, insert a letter for every arc of delta(S)
    cut = set(order)
    arc_of_arrival = {}
    for k, (dep, arr, i) in dirn.items():
        arc_of_arrival[arr] = k
    f = dict(part.split('=', 1) for part in desc.split())
    tw = [int(t) for t in f['t'].split(',')]
    newread = []
    for i, w in enumerate(words):
        # find the darts of beta_i in order: start at any arrival dart owned by i
        start = next(x for x, j in owner.items() if j == i)
        out = []
        cur = start
        other = {}
        for e1, e2 in arcs:
            other[e1] = e2
            other[e2] = e1
        while True:
            k = arc_of_arrival[cur]
            dep, arr, _ = dirn[k]
            if k in cut:
                out.append(a.lower() if dep[0] in S else a.upper())
            h = arr[0]
            if h >> 1 != g:
                out.append(LET[h])
            q = (tw[h >> 1] - arr[1]) % d[h]
            cur = other[(h ^ 1, q)]
            if cur == start:
                break
        newread.append(''.join(out))
    return newread, newdual


_spec2 = importlib.util.spec_from_file_location('dmc', os.path.join(here, 'round51_thick_dmcheck.py'))
dmc = importlib.util.module_from_spec(_spec2)
_spec2.loader.exec_module(dmc)



def calibrate(words, desc):
    """slide construction with S = {the G-hole of alpha_g} reproduces alpha_g itself: compare the constructed dual
    word with the traced one; returns (flip, ok) with flip the direction convention that reproduces all three"""
    arcs, d, owner, dual = trace_full(words, desc)

    def same_cyc(u, v):
        return len(u) == len(v) and (u in v + v)
    res = {}
    for flip in (False, True):
        good = True
        for g in range(3):
            r = slid_diagram(words, desc, 'xyz'[g], {2 * g + 1}, flip)
            if r is None:
                good = False
                break
            nr, nd = r
            if not (same_cyc(nd[g], dual[g]) and all(same_cyc(nr[i], words[i]) or same_cyc(nr[i], sh.red(words[i])) for i in range(3))):
                good = False
                break
        res[flip] = good
    return res


def dm_verdict(words, dual):
    if any(dmc.lem.red(w) != w for w in dual):
        return 'LOOP'
    return dmc.graph_ok(dual) or ('REDUCING_CUT' if not dmc.minimal(dual) else ('READING_NOT_MINIMAL' if not dmc.minimal(words) else 'DM'))


def main():
    rows = []
    for fn in sys.argv[1:]:
        for line in open(fn):
            f = line.rstrip('\n').split('\t')
            if len(f) < 4:
                continue
            rows.append((f[1], f[2], f[3]))
    verd = {}
    for r, desc, v in rows:
        verd.setdefault(canon_sp(r.split(',')), []).append(v)
    tot = {}
    done = set()
    for r, desc, v in rows:
        if v != 'DUALMIN':
            continue
        R0 = r.split(',')
        if (r, desc) in done:
            continue
        done.add((r, desc))
        L = sum(len(w) for w in R0)
        E = wgraph(R0)
        arcs, d = embedded_arcs(desc)
        cal = calibrate(R0, desc)
        tot[('calibration', 'ok' if cal[False] else 'FAILED')] = tot.get(('calibration', 'ok' if cal[False] else 'FAILED'), 0) + 1
        print('DM diagram, reading %s (length %d)%s' % (r, L, '' if cal[False] else '  CALIBRATION FAILED'))
        c0 = canon_sp(R0)
        for aut in sh.AUTS:
            a, A = aut[0], aut[1]
            im = [sh.apply(aut, w) for w in R0]
            if any(not w for w in im) or sum(len(w) for w in im) != L:
                continue
            c = canon_sp(im)
            if c == c0:
                continue
            S = set(LET.index(ch.swapcase()) for ch in set(A) | {a})
            cutS = sum(1 for u, w in E if (u in S) != (w in S))
            dega = sum(w.count(a) + w.count(a.swapcase()) for w in R0)
            bond = connected(S, E) and connected(set(range(6)) - S, E)
            dc, ncut = dual_cycle_ok(arcs, d, S)
            slidinfo = ''
            if dc:
                res = slid_diagram(R0, desc, a, S)
                if res is None:
                    slidinfo = ' slid:FAIL'
                else:
                    nr, nd = res
                    same = canon_sp([sh.red(w) if hasattr(sh, 'red') else w for w in nr]) == c and sum(map(len, nr)) == L
                    vv = dm_verdict(nr, nd)
                    slidinfo = ' slid: reading %s dual %s verdict %s' % ('=phi(R0)' if same else 'MISMATCH(' + ','.join(nr) + ')', ','.join(nd), vv)
                    tot[('slid', vv, 'match' if same else 'mismatch')] = tot.get(('slid', vv, 'match' if same else 'mismatch'), 0) + 1
            vs = verd.get(c)
            tag = 'not listed' if vs is None else ' '.join('%s:%d' % (k, vs.count(k)) for k in sorted(set(vs)))
            allw = vs is not None and all(x == 'WAVE' for x in vs)
            slid = 'alpha_%s over %s' % (a.lower(), '+'.join(sorted(set(ch.lower() for ch in A))))
            print('  %-6s %-22s S=%-6s cut %d deg %d  bond %-3s dualcycle %-3s  -> %s  diagrams %s%s' % (
                a + ':' + ''.join(sorted(A)), slid, ''.join(LET[s] for s in sorted(S)), cutS, dega,
                'yes' if bond else 'no', 'yes' if dc else 'no', ','.join(c), tag, '  ALL-WAVE' if allw else ''))
            if slidinfo:
                print('        ' + slidinfo)
            key = ('bond' if bond else 'nobond', 'dc' if dc else 'nodc', 'allwave' if allw else 'other')
            tot[key] = tot.get(key, 0) + 1
    print('# summary over level moves of DM diagrams: %s' % ', '.join('%s %d' % ('/'.join(k), n) for k, n in sorted(tot.items())))


if __name__ == '__main__':
    main()
