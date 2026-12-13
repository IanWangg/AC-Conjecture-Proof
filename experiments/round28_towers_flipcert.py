#!/usr/bin/env python3
"""Round 28 (towers): explicit cyclic-AC paths for an m = 2 flip closure found by round28_towers_flipsearch.py.

Given R, a rotation W of R^{+-1}, a short word c and v (a witness printed by the flip search), write
  PREFIX_A.path : AK(3) -> (b, v) (parent pointers of AK(3)'s free cap-CAP queue, then re-verified)
                  followed by the reversed Lemma F1 chain (b, v) -> ... -> (W c, v)   [v fixed];
  PREFIX_B.path : (W^{-1} c, v) -> ... -> (a, v)  (Lemma F1 chain, v fixed), then a breadth-first
                  chain of cyclic-product moves (a, v) -> (letter, letter).
Every line "   A B" is one state; consecutive states differ by one cyclic-product move
(A, B) -> (cycred(rot(A,i) rot(B^{+-1},j)), B) (or A, B exchanged), up to rotation/inversion of each
coordinate and a common signed letter permutation; this is re-checked here and again, as literal AC moves,
by experiments/round28_towers_cert.py, which turns each path into a coordinator-ac-v1 certificate in F2.
The closure in Q_2 = <x,y | R^2> is then: AK(3) ~AC sigma(AK(3)) (Round 27 Lean CokernelAutCert)
~AC (Wc, v) (certificate A) = (W^{-1}c, v) in Q_2 (W^{-1}c = W^{-2}.Wc, W^{-2} a conjugate of R^{-+2})
~AC (letter, letter) (certificate B).
Usage: python3 -B experiments/round28_towers_flipcert.py QUEUE CAP R W c v EXPANSIONS PREFIX
"""
import importlib.util, os, struct, sys, heapq
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('cpath', os.path.join(HERE, 'round27_cokernel_census_path.py'))
CP = importlib.util.module_from_spec(spec); spec.loader.exec_module(CP)
C = CP.C
inv, red, canon_pair, canon_rot = CP.inv, CP.red, CP.canon_pair, CP.canon_rot

def canon(w): return canon_rot(w) if w else w

def chain_fixed_v(u0, v, expansions):
    """Same best-first reduction as round28_towers_flipsearch.reduce_fixed_v, with parent pointers."""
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
            for P, Y in CP.successors(A, B):
                if len(P) + len(Y) > cap: continue
                k = canon_pair(P, Y)
                if k in par: continue
                par[k] = canon_pair(A, B); nxt.append((P, Y))
                if len(P) + len(Y) == 2:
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

def verify(chain):
    for s, t in zip(chain, chain[1:]):
        want = canon_pair(*t)
        assert any(canon_pair(P, Y) == want for P, Y in CP.successors(*s)), ('step not verified', s, t)

def main():
    qpath, cap, R, W, c, v, expansions, prefix = sys.argv[1:9]
    cap, expansions = int(cap), int(expansions)
    assert W in {w[j:] + w[:j] for w in (R, inv(R)) for j in range(len(R))}, 'W is not a rotation of R^{+-1}'
    upA = chain_fixed_v(W + c, v, expansions)     # W c -> ... -> b
    upB = chain_fixed_v(inv(W) + c, v, expansions)  # W^{-1} c -> ... -> a
    b, a = upA[-1], upB[-1]
    qp = queue_path(qpath, cap, b, v)
    assert canon_pair(*qp[-1]) == canon_pair(b, v)
    chainA = qp + [(u, v) for u in reversed(upA)][1:]   # qp ends in the orbit of (b, v)
    tail = bfs_to_basis(a, v)
    assert tail is not None, 'no basis reached'
    chainB = [(u, v) for u in upB] + [tuple(t) for t in tail[1:]]
    verify(chainA); verify(chainB)
    with open(prefix + '_A.path', 'w') as f:
        f.write('# AK(3) -> (W c, v); R=%s W=%s c=%s v=%s b=%s (queue part %d moves, Lemma F1 part %d moves)\n'
                % (R, W, c, v, b, len(qp) - 1, len(upA) - 1))
        for X, Y in chainA: f.write('   %s %s\n' % (X, Y))
    with open(prefix + '_B.path', 'w') as f:
        f.write('# (W^-1 c, v) -> basis; a=%s (Lemma F1 part %d moves, BFS part %d moves)\n'
                % (a, len(upB) - 1, len(tail) - 1))
        for X, Y in chainB: f.write('   %s %s\n' % (X, Y))
    print('W c =', W + c, ' W^-1 c =', inv(W) + c, ' v =', v)
    print('A: %d states, B: %d states; b = %s, a = %s; both paths re-verified' % (len(chainA), len(chainB), b, a))
    print('last state of B:', chainB[-1])

main()
