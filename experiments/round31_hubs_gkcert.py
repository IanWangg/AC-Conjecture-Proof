#!/usr/bin/env python3
"""Round 31, track `hubs`: the uniform hub bridge for G_k^(j) = (x^k Y X^(k-1) Y, (xY)^j Y^(j+1)).

G_k = G_k^(3) (types T(2,2k-1)+T(3,4)), H_k = G_k^(4) (types T(2,2k-1)+T(4,5)).

The bridge (research/round-31-hubs.md, Theorem 1), with W(a,b) := x^k y^a x^(1-k) y^b:
  theta0 : x -> x y^-(j+1), y -> y^-1      (involution)    theta0(s) = T1 := (x y^-j)^(j-1) x y
  sigma2 : x -> y^j x^-1,   y -> y^(j-1) x^-1                sigma2(s) = y^j T2 y^-j,
           T2 := (x y^-(j-1))^j x y
  R := W(1,-j)   (hub (k,j) up to y -> Y),  P := W(1,-(j-1)) (hub (k,j-1)),  Q := W(-j,1)
  part 1 (frame theta0):        (theta0 r, T1) -A-> (R, T1) -B-> (R, W(-(j-1),1))
  part 2 (frame iota theta0):   iota(R, W(-(j-1),1)) = (x^-k Q^-1 x^k, x^-k P^-1 x^k)
                                -C1-> (Q, P) -C2-> (T2, P) -C3-> (sigma2 s, P) -C4-> (sigma2 s, sigma2 r) -C5-> swap
  A: y^(j+1) is central mod T1 (theta0(r) = R there);  B: x^k y x^-k = R y^j x^-1 (hub collapse);
  C2: x^k y x^-k = P y^(j-1) x^-1 (hub collapse);      C4: y^j central mod T2 (sigma2(r) = g P g^-1 there).
The certificate is part 1 mapped by theta0^-1 = theta0 followed by part 2 mapped by (iota theta0)^-1,
then conjugation of both relators by y^-j.  It starts at (r, s) and ends at tau(r, s) letter for letter, with
  tau : x -> x Y,  y -> Y x Y,   matrix [[1,1],[-1,-2]]  (det -1, trace -1: hyperbolic, infinite order),
the same automorphism for every k and j.

Usage: python3 round31_hubs_gkcert.py --k K --j J --out PREFIX     (writes PREFIX.json and PREFIX_elem.json)
       python3 round31_hubs_gkcert.py --selftest KMAX JMAX           (internal check of all identities)
"""
import argparse
import json
import sys

INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def red(w):
    out = []
    for c in w:
        if out and out[-1] == INV[c]:
            out.pop()
        else:
            out.append(c)
    return ''.join(out)


def inv(w):
    return ''.join(INV[c] for c in reversed(w))


def pw(w, n):
    """w^n for an integer n (as a reduced word)"""
    if n >= 0:
        return red(w * n)
    return red(inv(w) * (-n))


def sub(w, img):
    """apply the endomorphism x -> img[0], y -> img[1]"""
    m = {'x': img[0], 'X': inv(img[0]), 'y': img[1], 'Y': inv(img[1])}
    return red(''.join(m[c] for c in w))


def W(k, a, b):
    return red(pw('x', k) + pw('y', a) + pw('x', 1 - k) + pw('y', b))


# ---- products of conjugates of a relator F:  list of (c, e) meaning prod c F^e c^-1 ----

def pc_eval(F, L):
    return red(''.join(c + (F if e == 1 else inv(F)) + inv(c) for c, e in L))


def pc_inv(L):
    return [(c, -e) for c, e in reversed(L)]


def pc_conj(g, L):
    return [(red(g + c), e) for c, e in L]


class Central:
    """Z central modulo <<F>>, with an explicit witness of [x, Z] (and [y, Z] = 1 in F2)."""

    def __init__(self, F, Z, wit_xZ):
        self.F, self.Z, self.wxZ = F, Z, wit_xZ
        assert pc_eval(F, wit_xZ) == red('x' + Z + 'X' + inv(Z)), 'bad [x,Z] witness'
        assert red('y' + Z + 'Y' + inv(Z)) == '', '[y,Z] must vanish in F2'

    def comm_letter(self, b, e):
        """witness for [b, Z^e] = b Z^e b^-1 Z^-e, b a letter, e = +-1"""
        if b in 'yY':
            return []
        if b == 'x':
            L = self.wxZ
        else:  # [x^-1, Z] = x^-1 [x,Z]^-1 x
            L = pc_conj('X', pc_inv(self.wxZ))
        if e == -1:  # [b, Z^-1] = Z^-1 [b,Z]^-1 Z
            L = pc_conj(inv(self.Z), pc_inv(L))
        return L

    def comm_word(self, B, e):
        """witness for [B, Z^e]:  [bB', Z^e] = b [B', Z^e] b^-1 [b, Z^e]"""
        L = []
        for i in range(len(B) - 1, -1, -1):
            L = pc_conj(B[i], L) + self.comm_letter(B[i], e)
        return L

    def collect(self, toks):
        """toks: list of letters and 'Z'/'z' (Z^+1 / Z^-1) tokens; returns (N, letters, total exponent) with
        word(toks) = N * letters * Z^total, N a product of conjugates of F^+-1.  The last Z-token that is
        followed by a letter is moved to the right end:  A Z^e B (Z-tail) = (A [B,Z^e]^-1 A^-1) A B Z^e (Z-tail)."""
        N = []
        toks = list(toks)
        val = lambda ts: red(''.join({'Z': self.Z, 'z': inv(self.Z)}.get(t, t) for t in ts))
        while True:
            pos = None
            for i, t in enumerate(toks):
                if t in 'Zz' and any(u not in 'Zz' for u in toks[i + 1:]):
                    pos = i
            if pos is None:
                break
            A = toks[:pos]
            e = 1 if toks[pos] == 'Z' else -1
            rest = toks[pos + 1:]
            nl = max(i for i, t in enumerate(rest) if t not in 'Zz') + 1
            B, Ztail = rest[:nl], rest[nl:]
            assert all(t not in 'Zz' for t in B)
            N = N + pc_conj(val(A), pc_inv(self.comm_word(''.join(B), e)))
            toks = A + B + [toks[pos]] + Ztail
        letters = ''.join(t for t in toks if t not in 'Zz')
        tot = sum(1 if t == 'Z' else -1 for t in toks if t in 'Zz')
        return N, letters, tot


# ---- move emission (coordinator format) ----

def mv_conj(i, w):
    return {'op': 'conj', 'i': i, 'w': w}


def mv_inv(i):
    return {'op': 'inv', 'i': i}


def mv_mulL(i, j, s):
    return {'op': 'mul', 'i': i, 'j': j, 'side': 'L', 'sign': s}


def mv_swap():
    return {'op': 'swap', 'i': 0, 'j': 1}


def emit_leftmul(i, L):
    """r_i <- (prod L) r_i  with L a product of conjugates of r_{1-i}; L applied right-to-left"""
    mv = []
    for c, e in reversed(L):
        mv += [mv_conj(i, inv(c)), mv_mulL(i, 1 - i, e), mv_conj(i, c)]
    return mv


def apply(t, m):
    t = list(t)
    op = m['op']
    if op == 'inv':
        t[m['i']] = inv(t[m['i']])
    elif op == 'conj':
        t[m['i']] = red(m['w'] + t[m['i']] + inv(m['w']))
    elif op == 'mul':
        i, j = m['i'], m['j']
        o = t[j] if m['sign'] == 1 else inv(t[j])
        t[i] = red(t[i] + o) if m['side'] == 'R' else red(o + t[i])
    elif op == 'swap':
        t = [t[1], t[0]]
    return t


def map_move(m, img):
    m = dict(m)
    if m['op'] == 'conj':
        m['w'] = sub(m['w'], img)
    return m


def build(k, j, check=True):
    r = W(k, -1, -1)                         # x^k Y X^(k-1) Y
    s = red(pw('xY', j) + pw('y', -(j + 1)))  # (xY)^j Y^(j+1)
    th0 = (red('x' + pw('y', -(j + 1))), 'Y')
    iota = ('X', 'Y')
    sig2 = (red(pw('y', j) + 'X'), red(pw('y', j - 1) + 'X'))
    p = red('x' + pw('y', -j))
    q = red('x' + pw('y', -(j - 1)))
    T1 = red(pw(p, j - 1) + 'xy')
    T2 = red(pw(q, j) + 'xy')
    R, P, Q = W(k, 1, -j), W(k, 1, -(j - 1)), W(k, -j, 1)
    Wm = W(k, -(j - 1), 1)
    assert sub(s, th0) == T1
    # ---------- part 1, frame theta0 ----------
    st = [sub(r, th0), T1]
    part1 = []
    # A: y^(j+1) central mod T1;  [x, Z] = (p^(1-j) T1 p^(j-1)) (p^-j T1^-1 p^j)
    Z1 = pw('y', j + 1)
    C1 = Central(T1, Z1, [(pw(p, 1 - j), 1), (pw(p, -j), -1)])
    toks = []
    for c in r:  # theta0(x) = x Z^-1, theta0(y) = y^-1
        toks += {'x': ['x', 'z'], 'X': ['Z', 'X'], 'y': ['Y'], 'Y': ['y']}[c]
    N, letters, tot = C1.collect(toks)
    assert red(letters + pw(Z1, tot)) == R, 'part A: collected word is not R'
    assert red(pc_eval(T1, N) + R) == st[0]
    part1 += emit_leftmul(0, pc_inv(N))
    # B: W = prod_{i=1}^{j-1} p^i R^-1 p^-i * T1
    LB = [(pw(p, i), -1) for i in range(1, j)]
    assert red(pc_eval(R, LB) + T1) == Wm, 'part B identity'
    part1 += emit_leftmul(1, LB)
    t = st
    for m in part1:
        t = apply(t, m)
    assert t == [R, Wm], 'part 1 end'
    # ---------- part 2, frame iota theta0 ----------
    st2 = [sub(R, iota), sub(Wm, iota)]
    assert st2 == [red(pw('x', -k) + inv(Q) + pw('x', k)), red(pw('x', -k) + inv(P) + pw('x', k))]
    part2 = [mv_conj(0, pw('x', k)), mv_inv(0), mv_conj(1, pw('x', k)), mv_inv(1)]
    # C2: Q = prod_{i=1}^{j} q^i P^-1 q^-i * T2  ->  T2 = (prod)^-1 Q
    LC = [(pw(q, i), -1) for i in range(1, j + 1)]
    assert red(pc_eval(P, LC) + T2) == Q, 'part C2 identity'
    part2 += emit_leftmul(0, pc_inv(LC))
    # C3
    part2 += [mv_conj(0, pw('y', j))]
    S2 = sub(s, sig2)
    # C4: Z2 = y^j central mod S2 = y^j T2 y^-j;  [x, Z2] = (q^-j T2 q^j)(q^-(j+1) T2^-1 q^(j+1)),
    #     rewritten with T2 = y^-j S2 y^j
    Z2 = pw('y', j)
    wit = [(red(pw(q, -j) + pw('y', -j)), 1), (red(pw(q, -(j + 1)) + pw('y', -j)), -1)]
    C2c = Central(S2, Z2, wit)
    toks = []
    for c in r:  # sigma2(x) = Z2 x^-1, sigma2(y) = y^(j-1) x^-1
        toks += {'x': ['Z', 'X'], 'X': ['x', 'z'],
                 'y': list(pw('y', j - 1)) + ['X'], 'Y': ['x'] + list(pw('y', -(j - 1)))}[c]
    N2, letters2, tot2 = C2c.collect(toks)
    g = red(pw('x', -(k - 1)) + pw('y', -(j - 1)))
    gPg = red(g + P + inv(g))
    assert red(letters2 + pw(Z2, tot2)) == gPg, 'part C4: collected word is not g P g^-1'
    assert red(pc_eval(S2, N2) + gPg) == sub(r, sig2)
    part2 += [mv_conj(1, g)] + emit_leftmul(1, N2)
    part2 += [mv_swap()]
    t = st2
    for m in part2:
        t = apply(t, m)
    assert t == [sub(r, sig2), S2], 'part 2 end'
    # ---------- assemble in the frame of (r, s) ----------
    al1 = th0                                  # theta0^-1 = theta0
    al2 = (red(pw('y', j + 1) + 'X'), 'y')       # (iota theta0)^-1 = theta0 iota
    moves = [map_move(m, al1) for m in part1] + [map_move(m, al2) for m in part2]
    moves += [mv_conj(0, pw('y', -j)), mv_conj(1, pw('y', -j))]
    tau = ('xY', 'YxY')
    t = [r, s]
    peak = len(r) + len(s)
    for m in moves:
        t = apply(t, m)
        peak = max(peak, len(t[0]) + len(t[1]))
    target = [sub(r, tau), sub(s, tau)]
    if check:
        assert t == target, 'final state is not tau(start)'
    cert = {'start': [r, s], 'generators': 'xy', 'moves': moves, 'target': target, 'stable': False,
            'automorphism': {'x': tau[0], 'y': tau[1], 'matrix': [[1, 1], [-1, -2]]},
            'peak_total_length': peak,
            'note': 'round31 hubs: uniform hub bridge for G_k^(j), k=%d, j=%d (research/round-31-hubs.md Thm 1)' % (k, j)}
    return cert


def elementary_cert(cert):
    # expand swaps explicitly with recorded values
    moves = []
    t = list(cert['start'])
    for m in cert['moves']:
        if m['op'] == 'swap':
            a, b = t
            seq = [('multiply', 0, 1, None), ('invert', 1, None, None), ('multiply', 1, 0, None),
                   ('conjw', 1, b, None), ('invert', 1, None, None), ('multiply', 0, 1, None),
                   ('conjw', 0, inv(a), None), ('invert', 1, None, None)]
            for op, i, x, _ in seq:
                if op == 'multiply':
                    moves.append({'op': 'multiply', 'i': i, 'j': x})
                elif op == 'invert':
                    moves.append({'op': 'invert', 'i': i})
                else:
                    for c in reversed(x):
                        moves.append({'op': 'conjugate', 'i': i, 'g': c})
            t = apply(t, m)
            continue
        if m['op'] == 'inv':
            moves.append({'op': 'invert', 'i': m['i']})
        elif m['op'] == 'conj':
            for c in reversed(m['w']):
                moves.append({'op': 'conjugate', 'i': m['i'], 'g': c})
        elif m['op'] == 'mul':
            i, j, s = m['i'], m['j'], m['sign']
            rj = t[j] if s == 1 else inv(t[j])
            if s == -1:
                moves.append({'op': 'invert', 'i': j})
            moves.append({'op': 'multiply', 'i': i, 'j': j})
            if s == -1:
                moves.append({'op': 'invert', 'i': j})
            for c in reversed(rj):
                moves.append({'op': 'conjugate', 'i': i, 'g': c})
        t = apply(t, m)
    # replay
    u = list(cert['start'])
    for m in moves:
        if m['op'] == 'invert':
            u[m['i']] = inv(u[m['i']])
        elif m['op'] == 'multiply':
            u[m['i']] = red(u[m['i']] + u[m['j']])
        else:
            c = m['g']
            u[m['i']] = red(c + u[m['i']] + INV[c])
    assert u == cert['target'], 'elementary replay mismatch'
    return {'format': 'ordinary-ac-elementary-v1', 'start': cert['start'], 'target': cert['target'],
            'moves': moves, 'automorphism': cert['automorphism'], 'note': cert['note'] + ' (elementary expansion)'}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--k', type=int)
    ap.add_argument('--j', type=int, default=3)
    ap.add_argument('--out')
    ap.add_argument('--selftest', nargs=2, type=int)
    a = ap.parse_args()
    if a.selftest:
        n = 0
        for k in range(0, a.selftest[0] + 1):
            for j in range(1, a.selftest[1] + 1):
                c = build(k, j)
                e = elementary_cert(c)
                n += 1
        print('selftest ok: %d (k, j) pairs, k = 0..%d, j = 1..%d' % (n, a.selftest[0], a.selftest[1]))
        return
    c = build(a.k, a.j)
    e = elementary_cert(c)
    json.dump(c, open(a.out + '.json', 'w'), indent=0)
    json.dump(e, open(a.out + '_elem.json', 'w'), indent=0)
    print('k=%d j=%d start %s target %s moves %d elementary %d peak %d' % (
        a.k, a.j, c['start'], c['target'], len(c['moves']), len(e['moves']), c['peak_total_length']))


if __name__ == '__main__':
    main()
