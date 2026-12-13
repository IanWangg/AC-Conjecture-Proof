#!/usr/bin/env python3
"""Round 28 (towers): the m = 2 "flip" behind the tower closures, and its m >= 3 analogues.

Input: a round24-quotient-ac-v1 certificate for <x,y | R^2> with exactly ONE QSUB step.
Every other move (INV, RMUL, CONJ) is an AC move in the free group F2, so:
  (i)  the start pair AK(3) is AC-equivalent IN F2 to the pair (u, v) just before the QSUB;
  (ii) the pair (w, v) just after the QSUB is AC-equivalent IN F2 to (x, y).
The script replays the certificate independently, checks that u = W c with W a cyclic rotation of
R^{+-1} (c a short word) and that w is freely conjugate to W^{-1} c, and prints both pairs.
In Q_m = <x,y | R^m> one has W = W^{1-m}, so AK(3) ~AC (W^{1-m} c, v) in Q_m for every m.
For m = 3..MMAX it then shortens W^{1-m} c by moves u <- (u * conjugate of v^{+-1}) up to conjugacy
(v fixed; each is a composite of AC moves in F2) and prints the reduced pair, whose AC-triviality
in Q_m would close the tower at m (tested separately with round26_qn_bfs.cpp).
Usage: python3 -B experiments/round28_towers_flip.py CERT.json R [MMAX] [MAXSTATES]
"""
import json, sys, heapq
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
    while len(w) > 1 and w[0] == INV[w[-1]]: w = w[1:-1]
    return w
def canon(w):
    if not w: return w
    wi = inv(w)
    return min([w[i:] + w[:i] for i in range(len(w))] + [wi[i:] + wi[:i] for i in range(len(wi))])
def conj_free(a, b):
    a, b = cyc(a), cyc(b)
    return len(a) == len(b) and (a == b == '' or b in a + a)
def reduce_fixed_v(u0, v, maxst):
    vrots = [w[j:] + w[:j] for w in (v, inv(v)) for j in range(len(v))]
    start = canon(cyc(u0)); par = {start: None}; h = [(len(start), start)]; best = start
    while h and len(par) < maxst:
        L, u = heapq.heappop(h)
        if len(u) < len(best): best = u
        for i in range(len(u)):
            ur = u[i:] + u[:i]
            for vr in vrots:
                w = canon(cyc(ur + vr))
                if w not in par:
                    par[w] = u; heapq.heappush(h, (len(w), w))
    path = []; w = best
    while w is not None: path.append(w); w = par[w]
    return best, path[::-1], len(par)
def main():
    cert, R = sys.argv[1], sys.argv[2]
    mmax = int(sys.argv[3]) if len(sys.argv) > 3 else 5
    maxst = int(sys.argv[4]) if len(sys.argv) > 4 else 6000
    d = json.load(open(cert))
    assert d['relators'] == [R * 2], 'certificate is not for <x,y | R^2>'
    u = [fr(w) for w in d['start']]; pre = post = None; nq = 0
    for m in d['moves']:
        op, i = m[0], m[1]
        if op == 'INV': u[i] = inv(u[i])
        elif op == 'RMUL': u[i] = fr(u[i] + (u[1 - i] if m[2] == 1 else inv(u[1 - i])))
        elif op == 'CONJ': u[i] = fr(inv(m[2]) + u[i] + m[2])
        elif op == 'QSUB':
            nq += 1; pre = (i, list(u)); u[i] = fr(m[2]); post = list(u)
    assert nq == 1 and u == ['x', 'y'], (nq, u)
    i, P = pre; ui, v = P[i], P[1 - i]
    print('start', d['start'], '->  (in F2)  pre-substitution pair  u = %s, v = %s' % (ui, v))
    found = None
    for e, RR in ((1, R), (-1, inv(R))):
        for r in range(len(RR)):
            W = RR[r:] + RR[:r]
            uc = cyc(ui)                      # cyclic occurrence of W in the cyclic word of u
            k = (uc + uc).find(W)
            if 0 <= k < len(uc) and len(W) <= len(uc):
                rot = (uc + uc)[k:k + len(uc)]
                c = rot[len(W):]              # u is conjugate to W c
                found = (W, c, e, r); break
        if found: break
    assert found, 'u does not contain a full rotation of R^{+-1}'
    W, c, e, r = found
    print('  u ~ W c  with W = rotation %d of %s = %s, c = %s' % (r, 'R' if e == 1 else 'R^-1', W, c or '1'))
    print('  post-substitution pair (in F2 AC-equivalent to (x,y)):  w = %s, v = %s' % (post[i], post[1 - i]))
    assert conj_free(post[i], inv(W) + c), 'w is not conjugate to W^-1 c'
    print('  check: w is freely conjugate to W^-1 c: OK')
    for mm in range(3, mmax + 1):
        uu = fr(inv(W) * (mm - 1) + c)
        best, path, n = reduce_fixed_v(uu, v, maxst)
        print('  m = %d: (W^%d c, v): |W^%d c| = %d  ->  reduced pair (%s, %s), total length %d (%d states)'
              % (mm, 1 - mm, 1 - mm, len(cyc(uu)), best, v, len(best) + len(v), n))
main()
