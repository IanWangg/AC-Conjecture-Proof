#!/usr/bin/env python3
"""Round 29 (levels): certificate builder for m = 2 flip witnesses whose Lemma F1 chain cannot be replayed
in reverse by experiments/round28_towers_flipcert.py (its verify() only accepts cyclic-product moves in the
direction AK(3) -> (W c, v); a reduction step u -> cycred(rot(u) rot(v^{+-1})) that cancels across the cyclic
reduction has no single-move inverse of that form).

Same chains as round28_towers_flipcert.py (functions copied verbatim: best-first Lemma F1 chain with parent
pointers, queue path, BFS tail), but the Lemma F1 part of path A is made literal in the FORWARD (reducing)
direction (W c, v) -> (b, v) and then inverted move by move (inv -> inv, conj w -> conj w^-1,
mul i j -> inv j, mul i j, inv j).  Everything else as in round29_levels_flipcert.py (whose helpers are
imported), then experiments/round28_towers_flipq.py builds the round24-quotient-ac-v1 certificate.
Usage: python3 -B experiments/round29_levels_flipcert2.py QUEUE CAP R W c v TAG OUTDIR [EXP]
"""
import heapq
import importlib.util
import os
import struct
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, file))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


FC = load('r29fc', 'round29_levels_flipcert.py')
CP = load('cpath', 'round27_cokernel_census_path.py')
C = CP.C
red, canon_pair, canon_rot = CP.red, CP.canon_pair, CP.canon_rot
inv, fr, G, P = FC.inv, FC.fr, FC.G, FC.P


def canon(w): return canon_rot(w) if w else w


def chain_fixed_v(u0, v, expansions):
    vrots = [w[j:] + w[:j] for w in (v, inv(v)) for j in range(len(v))]
    start = canon(red(u0)); par = {start: None}; h = [(len(start), start)]; best = start; k = 0
    while h and k < expansions:
        L, u = heapq.heappop(h); k += 1
        if len(u) < len(best): best = u
        for i in range(len(u)):
            ur = u[i:] + u[:i]
            for vr in vrots:
                w = red(ur + vr)
                if len(w) > L + 2: continue
                w = canon(w)
                if w not in par:
                    par[w] = u; heapq.heappush(h, (len(w), w))
    path = []; w = best
    while w is not None: path.append(w); w = par[w]
    return path[::-1]


def bfs_to_basis(a, v, slack=4, maxst=200000):
    s0 = canon_pair(a, v); cap = len(a) + len(v) + slack
    par = {s0: None}; frontier = [(a, v)]
    while frontier and len(par) < maxst:
        nxt = []
        for A, B in frontier:
            for Pp, Y in CP.successors(A, B):
                if len(Pp) + len(Y) > cap: continue
                k = canon_pair(Pp, Y)
                if k in par: continue
                par[k] = canon_pair(A, B); nxt.append((Pp, Y))
                if len(Pp) + len(Y) == 2:
                    chain = []; t = k
                    while t is not None: chain.append(t); t = par[t]
                    return chain[::-1]
        frontier = nxt
    return None


def queue_path(qpath, cap, A, B):
    want = canon_pair(A, B)
    N3, order = C.setup_codes(cap)
    data = open(qpath, 'rb').read(); n = len(data) // 12
    recs = [struct.unpack_from('<QI', data, 12 * i) for i in range(n)]
    hit = None
    for i, (k, par) in enumerate(recs):
        X, Y = C.unkey(k, N3, order)
        if canon_pair(X, Y) == want: hit = i; break
    assert hit is not None, 'pair not in component'
    chain = []; i = hit
    while True:
        k, par = recs[i]; chain.append(C.unkey(k, N3, order))
        if par == 0xFFFFFFFF: break
        i = par
    return chain[::-1]


def strip(w):
    h, core = '', fr(w)
    while len(core) > 1 and core[0] == FC.INV[core[-1]]:
        h += core[0]; core = core[1:-1]
    return h, core


def align_word(e, d, i):
    """moves (on coordinate i) turning the literal word e into the literal word d, when cyc(e), cyc(d)
    are rotations of each other or of each other's inverse; None otherwise."""
    he, ce = strip(e); hd, cd = strip(d)
    mv = [('conj', i, inv(he))] if he else []
    rots = lambda w: [w[k:] + w[:k] for k in range(len(w))]
    if cd not in rots(ce):
        if cd not in rots(inv(ce)): return None
        mv.append(('inv', i)); ce = inv(ce)
    k = rots(ce).index(cd)
    if k: mv.append(('conj', i, inv(ce[:k])))
    if hd: mv.append(('conj', i, hd))
    return mv


def invert(moves):
    out = []
    for m in reversed(moves):
        if m[0] == 'inv': out.append(m)
        elif m[0] == 'conj': out.append(('conj', m[1], inv(m[2])))
        else: out += [('inv', m[2]), ('mul', m[1], m[2]), ('inv', m[2])]
    return out


def main():
    q, cap, R, W, c, v, tag, outdir = sys.argv[1:9]
    exp = int(sys.argv[9]) if len(sys.argv) > 9 else 12
    assert W in {w[j:] + w[:j] for w in (R, inv(R)) for j in range(len(R))}
    upA = chain_fixed_v(W + c, v, exp)
    upB = chain_fixed_v(inv(W) + c, v, exp)
    b, a = upA[-1], upB[-1]
    qp = queue_path(q, int(cap), b, v)
    tail = bfs_to_basis(a, v)
    assert tail is not None, 'no basis reached'
    # forward literal Lemma F1 chain (core(Wc), v) -> (b, v)
    hW, coreW = strip(W + c)
    resF = FC.literal([(u, v) for u in upA], [coreW, v])
    assert resF is not None, 'forward chain does not start at (Wc, v)'
    pair2, moves2 = resF
    found = None
    for sig in FC.SIGS:
        mu = FC.sig_map(sig)
        start = [''.join(mu[ch] for ch in w) for w in ['xxxYYYY', 'xyxYXY']]
        res = FC.literal(qp, start)
        if res is None: continue
        pair1, moves1 = res
        for sw in (False, True):
            p1, m1 = list(pair1), list(moves1)
            if sw:
                m1 = m1 + G.swap_moves(p1[0], p1[1]); p1 = G.replay(start, m1)
            a0 = align_word(p1[0], pair2[0], 0); a1 = align_word(p1[1], pair2[1], 1)
            if a0 is None or a1 is None: continue
            mv = m1 + a0 + a1
            if G.replay(start, mv) != list(pair2): continue
            mv = mv + invert(moves2)
            if G.replay(start, mv) == [coreW, v]:
                found = (sig, start, mv); break
        if found: break
    assert found, 'no signed start connects to the forward chain'
    sig, startA, movesA = found
    certA = os.path.join(outdir, 'round29_levels_%s_flipA.json' % tag)
    FC.write_cert(certA, startA, [coreW, v], movesA,
                  'Round 29 levels: %s ~AC (W c, v) in F2 (W=%s c=%s v=%s; Lemma F1 part inverted)' % (startA, W, c, v))
    b0 = fr(inv(W) + c)
    hB, coreB = strip(b0)
    pre = [('conj', 0, inv(hB))] if hB else []
    chB = [(u, v) for u in upB] + [tuple(t) for t in tail[1:]]
    last = chB[-1]
    target = last[0] if len(last[0]) == 1 else last[1]
    resB = FC.literal(chB, [coreB, v], target)
    assert resB is not None, 'path B does not start at (W^-1 c, v)'
    pairB, movesB = resB
    movesB = pre + movesB
    assert G.replay([b0, v], movesB) == pairB
    certB = os.path.join(outdir, 'round29_levels_%s_flipB.json' % tag)
    FC.write_cert(certB, [b0, v], pairB, movesB, 'Round 29 levels: (W^-1 c, v) ~AC basis in F2 (W=%s c=%s v=%s)' % (W, c, v))
    out = os.path.join(outdir, 'round29_levels_%s_m2.json' % tag)
    subprocess.run([sys.executable, '-B', os.path.join(HERE, 'round28_towers_flipq.py'), R, W, c, v, sig, certA, certB, out],
                   check=True)
    print('sig', sig, 'A moves', len(movesA), 'B moves', len(movesB), '->', out)


if __name__ == '__main__':
    main()
