#!/usr/bin/env python3
"""Round 28 (towers): targeted search for an m = 2 "flip" closure of a tower Q_2 = <x,y | R^2>.

For each cyclic rotation W of R^{+-1}, each v in a candidate list (the cyclic classes, under the 8
signed letter permutations and inversion, of the second coordinates of the three known flips:
xxyXyXY, YXXyyx, XYYxxy) and each word c of length <= 2 with det[exp(c); exp(v)] = +-1, test
  (A) shorten W^{-1}c by u <- u * (conjugate of v^{+-1}) up to conjugacy (v fixed; each step is a
      composite of AC moves in F2, Lemma F1).  Accept if the result a is primitive in F2 and v maps
      to a generator of F2/<<a>> = Z.  Then (W^{-1}c, v) ~AC (x, y) in F2 (proved criterion,
      report section 2.2: Whitehead-reduce a to a letter, then Lemma F1 with the roles swapped).
  (B) shorten W c the same way and look the pair (b, v) up in AK(3)'s exhausted free cyclic-AC
      component (qbfs queue, cap CAP, D8 symmetry; all 8 letter images of the query are tried).
If (A) and (B) both hold: AK(3) ~AC (b, v) ~AC (Wc, v) in F2, (Wc, v) ~AC (W^{-1}c, v) in Q_2
(W^2 = 1 there; one relator substitution), and (W^{-1}c, v) ~AC (x, y): the tower closes at m = 2.
Sanity check: run it on L20_5, L22_2, L22_5 (closed in this round) before reading a negative result.
A negative result only says this narrow family contains no closure.
Usage: python3 -B experiments/round28_towers_flipsearch.py AK3_QUEUE CAP R [EXPANSIONS] [M] [EXPANSIONS_A]
With M > 2, test (B) first and then (A) for W^{1-M} c instead of W^{-1} c (in Q_M, W = W^{1-M}): a hit closes
Q_M = <x,y | R^M> in the same way (one substitution by a conjugate of R^{+-M}).
"""
import sys, os, heapq
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round27_cokernel_coord_census import read_queue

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
def expo(w): return (w.count('x') - w.count('X'), w.count('y') - w.count('Y'))

SIGNED = []
for swap in (False, True):
    for sx in (False, True):
        for sy in (False, True):
            a, b = ('y', 'x') if swap else ('x', 'y')
            A, B = a.upper(), b.upper()
            if sx: a, A = A, a
            if sy: b, B = B, b
            SIGNED.append({'x': a, 'X': A, 'y': b, 'Y': B})
def apply_map(m, w): return ''.join(m[c] for c in w)

def reduce_fixed_v(u0, v, expansions):
    vrots = [w[j:] + w[:j] for w in (v, inv(v)) for j in range(len(v))]
    start = canon(cyc(u0)); seen = {start}; h = [(len(start), start)]; best = start; k = 0
    while h and k < expansions:
        L, u = heapq.heappop(h); k += 1
        if len(u) < len(best): best = u
        for i in range(len(u)):
            ur = u[i:] + u[:i]
            for vr in vrots:
                w = cyc(ur + vr)
                if len(w) > L + 2: continue
                w = canon(w)
                if w not in seen:
                    seen.add(w); heapq.heappush(h, (len(w), w))
    return best

# Whitehead automorphisms of F2 of the second kind (non-inner): x->xy, x->xY, x->yx, x->Yx, and with x<->y
WH = []
for s, t in (('x', 'y'), ('y', 'x')):
    S, T = s.upper(), t.upper()
    for img in (s + t, s + T, t + s, T + s):
        m = {s: img, S: inv(img), t: t, T: T}
        WH.append(m)
def subst(m, w): return fr(''.join(m[c] for c in w))
def criterion_trivial(a, v):
    """a primitive and v a generator modulo <<a>>  =>  (a, v) ~AC (x, y) in F2."""
    a = cyc(a)
    while True:
        best = None
        for m in WH:
            a2 = cyc(subst(m, a))
            if len(a2) < len(a) and (best is None or len(a2) < len(best[0])):
                best = (a2, m)
        if best is None: break
        a, m = best; v = subst(m, v)
    if len(a) != 1: return False
    # a is conjugate to a letter z^{+-1}; v must have exponent +-1 in the other letter
    ex = expo(v)
    return abs(ex[1]) == 1 if a in 'xX' else abs(ex[0]) == 1

def main():
    qf, cap, R = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    expansions = int(sys.argv[4]) if len(sys.argv) > 4 else 12
    M = int(sys.argv[5]) if len(sys.argv) > 5 else 2
    expA = int(sys.argv[6]) if len(sys.argv) > 6 else expansions
    comp = set()
    for A, B in read_queue(qf, cap):
        comp.add(tuple(sorted((canon(A), canon(B)))))
    print('AK(3) component states', len(comp))
    vs = set()
    for v0 in ('xxyXyXY', 'YXXyyx', 'XYYxxy'):
        for m in SIGNED:
            vs.add(canon(apply_map(m, v0)))
    vs = sorted(vs)
    cs = ['x', 'X', 'y', 'Y'] + [a + b for a in 'xXyY' for b in 'xXyY' if b != INV[a]]
    Ws = sorted({w[j:] + w[:j] for w in (R, inv(R)) for j in range(len(R))})
    print('R', R, '|W|', len(Ws), '|v|', len(vs), '|c|', len(cs))
    nA = nB = ntr = 0; hits = []
    for v in vs:
        ev = expo(v)
        for c in cs:
            ec = expo(c)
            if abs(ec[0] * ev[1] - ec[1] * ev[0]) != 1: continue
            for W in Ws:
                ntr += 1
                if M == 2:
                    a = reduce_fixed_v(inv(W) + c, v, expansions)
                    if not criterion_trivial(a, v): continue
                    nA += 1
                b = reduce_fixed_v(W + c, v, expansions)
                found = False
                for m in SIGNED:
                    if tuple(sorted((canon(apply_map(m, b)), canon(apply_map(m, v))))) in comp:
                        found = True; break
                if not found: continue
                if M > 2:
                    nB += 1
                    a = reduce_fixed_v(inv(W) * (M - 1) + c, v, expA)
                    if not criterion_trivial(a, v): continue
                    nA += 1
                hits.append((W, c, v, a, b))
                print('HIT M=%d W=%s c=%s v=%s  (W^%d c, v) -> (%s, v) trivial by criterion;  (W c, v) -> (%s, v) in AK(3) component'
                      % (M, W, c, v, 1 - M, a, b), flush=True)
    if M == 2: print('triples', ntr, 'passing (A)', nA, 'hits (A)+(B)', len(hits))
    else: print('M', M, 'triples', ntr, 'passing (B)', nB, 'hits (B)+(A)', len(hits))

main()
