#!/usr/bin/env python3
"""Round 51 (track thick): independent check that a genus-3 diagram is DOUBLY MINIMAL (research/round-51-thick.md
section 2).  Written for this round; no code shared with the C++ engines (the tracing follows the witness conventions
of Round 46's exact test, as re-implemented independently in experiments/round47_thick_wavecheck.py).

Input lines: "w1,w2,w3<TAB>pairs=p:w.p:w... rot=darts|...|darts t=tx,ty,tz[<TAB>...]" (the triple and the witness of
`round51_thick_dm --dmenum` (.dm.tsv columns 3, 4) or of `--dtest --list` (columns 2, 3)).
For each diagram:
  1. trace the beta curves in the alpha-cut sphere and check that they read w1, w2, w3 (cyclic words up to inversion);
  2. read the DUAL reading: alpha_g read along its positions 0..d-1 on hole 2g, letter b_i (b_i^-1) when the crossing is
     traversed by beta_i in the orientation of w_i from the x-side (from the X-side);
  3. the diagram is DM iff the dual words are cyclically reduced (no alpha-arc with both ends on one hole), the dual
     Whitehead graph is connected without cut vertex, and no Whitehead automorphism shortens the dual reading
     (explicit application of all Whitehead automorphisms of F_3, own implementation in round51_thick_lemmas.py), and
     the reading itself is Whitehead-minimal (same test).
Output per line: "DM" or the first failing test, plus the dual reading; summary counts at the end.
Usage: python3 -I -B round51_thick_dmcheck.py [--cols 3,4] < FILE
"""
import importlib.util
import os
import sys

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('lem', os.path.join(here, 'round51_thick_lemmas.py'))
lem = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lem)

PU, PV = [], []
for a in range(6):
    for b in range(a + 1, 6):
        PU.append(a)
        PV.append(b)
LET = 'xXyYzZ'


def least_rot(w):
    return min(tuple(w[i:] + w[:i]) for i in range(len(w)))


def canon(w):
    inv = [h ^ 1 for h in reversed(w)]
    return min(least_rot(w), least_rot(inv))


def trace(words, desc):
    f = dict(part.split('=', 1) for part in desc.split())
    ep, wt = [], []
    for tok in f['pairs'].split('.'):
        p, w = tok.split(':')
        ep.append(int(p))
        wt.append(int(w))
    rot = [[int(t) for t in blk.split(',') if t != ''] for blk in f['rot'].split('|')]
    tw = [int(t) for t in f['t'].split(',')]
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
        if pos != d[v]:
            raise ValueError('degree mismatch')
    other = {}
    for e in range(len(ep)):
        u, v, w = PU[ep[e]], PV[ep[e]], wt[e]
        for j in range(w):
            a = (u, start[2 * e] + j)
            b = (v, start[2 * e + 1] + w - 1 - j)
            other[a] = b
            other[b] = a
    seen = set()
    cycles = []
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
    owner = {}      # dart (h, p) read in the orientation of words[i] -> i
    for i, w in enumerate(words):
        wl = [LET.index(c) for c in w]
        found = False
        for cw, darts in cycles:
            if len(cw) == len(wl) and least_rot(cw) == least_rot(wl) and not any(x in owner for x in darts):
                for x in darts:
                    owner[x] = i
                found = True
                break
        if not found:
            raise ValueError('curve %d (%s) not traced' % (i, w))
    if len(owner) != sum(d) // 2:
        raise ValueError('traced curves do not cover the diagram')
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
    return dual


def graph_ok(ws):
    """connected and no cut vertex (Whitehead graph of cyclically reduced words)"""
    adj = {c: set() for c in LET}
    for w in ws:
        n = len(w)
        for i in range(n):
            a, b = w[i].swapcase(), w[(i + 1) % n]
            adj[a].add(b)
            adj[b].add(a)
    verts = [c for c in LET if adj[c]]

    def conn(skip):
        vs = [v for v in verts if v != skip]
        if not vs:
            return True
        st = [vs[0]]
        vis = {vs[0]}
        while st:
            u = st.pop()
            for v in adj[u]:
                if v != skip and v not in vis:
                    vis.add(v)
                    st.append(v)
        return len(vis) == len(vs)
    if not conn(None):
        return 'DISCONNECTED'
    for v in verts:
        if not conn(v):
            return 'CUTVERTEX'
    return None


def minimal(ws):
    L = sum(len(w) for w in ws)
    for a in lem.AUTS:
        if sum(len(lem.apply(a, w)) for w in ws) < L:
            return False
    return True


def main():
    cols = (2, 3)
    if '--cols' in sys.argv:
        c = sys.argv[sys.argv.index('--cols') + 1].split(',')
        cols = (int(c[0]) - 1, int(c[1]) - 1)
    cnt = {}
    for line in sys.stdin:
        if not line.strip() or line.startswith('#'):
            continue
        f = line.rstrip('\n').split('\t')
        words, desc = f[cols[0]].split(','), f[cols[1]]
        try:
            dual = trace(words, desc)
        except ValueError as e:
            v, dual = 'TRACE_ERROR(%s)' % e, []
        else:
            if any(lem.red(w) != w for w in dual):
                v = 'LOOP'
            else:
                v = graph_ok(dual) or ('REDUCING_CUT' if not minimal(dual) else ('READING_NOT_MINIMAL' if not minimal(words) else 'DM'))
        cnt[v] = cnt.get(v, 0) + 1
        print(v, ','.join(words), ','.join(dual), sep='\t')
    for k, n in sorted(cnt.items()):
        print('# %s %d' % (k, n))


if __name__ == '__main__':
    main()
