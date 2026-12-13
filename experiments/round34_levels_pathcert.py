#!/usr/bin/env python3
"""Round 34 (levels): turn a Round 27 census path (cyclic-product moves up to rotation, inversion and signed letter
permutations, experiments/round27_cokernel_census_path.py) into an explicit AC certificate in the JSON format of
experiments/round24_coordinator_acverify.py, starting from AK(3) = (xxxYYYY, xyxYXY) itself.  No automorphism is applied:
the signed letter permutations of the path are absorbed into a running relabelling tau, so the certificate ends at
tau(target pair) (up to conjugation/inversion, then normalised to the printed target words).
Usage: python3 -B round34_levels_pathcert.py QUEUE CAP TARGET_RELATOR OUT.json
"""
import importlib.util, json, os, struct, sys
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('cp', os.path.join(HERE, 'round27_cokernel_census_path.py'))
P = importlib.util.module_from_spec(spec); spec.loader.exec_module(P)
C = P.C
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
def fred(w):
    out = []
    for c in w:
        if out and out[-1] == INV[c]: out.pop()
        else: out.append(c)
    return ''.join(out)
def inv(w): return ''.join(INV[c] for c in reversed(w))
def app(m, w): return ''.join(m[c] for c in w)
def compose(m1, m2): return {c: m1[m2[c]] for c in 'xXyY'}          # m1 o m2
def minv(m): return {v: k for k, v in m.items()}
def rotclass(w): return P.canon_rot(P.red(w))                          # cyclic class up to inversion
def conj_to(a, T):
    """word w with fred(w a w^-1) == T, given that a is a free conjugate of T (both freely reduced); None otherwise."""
    # a = g c g^-1 with c cyclically reduced
    i, j = 0, len(a)
    while j - i >= 2 and a[i] == INV[a[j - 1]]: i += 1; j -= 1
    g, c = a[:i], a[i:j]
    for r in range(len(c)):
        if c[r:] + c[:r] == T:
            w = inv(c[:r]) + inv(g)          # c1^-1 g^-1, c = c1 c2, T = c2 c1
            assert fred(w + a + inv(w)) == T
            return fred(w)
    return None
def main():
    qpath, cap, target, outf = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
    tc = C.canon(target)
    N3, order = C.setup_codes(cap)
    data = open(qpath, 'rb').read()
    recs = [struct.unpack_from('<QI', data, 12 * i) for i in range(len(data) // 12)]
    hit = next(i for i, (k, par) in enumerate(recs) if tc in (C.canon(C.unkey(k, N3, order)[0]), C.canon(C.unkey(k, N3, order)[1])))
    chain = []; i = hit
    while True:
        k, par = recs[i]; chain.append(C.unkey(k, N3, order))
        if par == 0xFFFFFFFF: break
        i = par
    chain.reverse()
    actual = ['xxxYYYY', 'xyxYXY']; moves = []
    # initial relabelling: actual[idx[0]] ~ tau(A), actual[idx[1]] ~ tau(B)
    A, B = chain[0]; init = None
    for m in C.SYMS:
        for idx in ((0, 1), (1, 0)):
            if rotclass(actual[idx[0]]) == rotclass(app(m, A)) and rotclass(actual[idx[1]]) == rotclass(app(m, B)):
                init = (m, list(idx)); break
        if init: break
    tau, idx = init
    for s, t in zip(chain, chain[1:]):
        found = None
        for xi in (0, 1):
            X, Y = (s[0], s[1]) if xi == 0 else (s[1], s[0])
            for sg, Yv in ((1, Y), (-1, inv(Y))):
                for i1 in range(len(X)):
                    for j1 in range(len(Yv)):
                        Pw = P.red(X[i1:] + X[:i1] + Yv[j1:] + Yv[:j1])
                        if Pw and P.canon_pair(Pw, Y) == P.canon_pair(*t):
                            found = (xi, sg, i1, j1, Pw); break
                    if found: break
                if found: break
            if found: break
        assert found, ('no move', s, t)
        xi, sg, i1, j1, Pw = found
        X, Y = (s[0], s[1]) if xi == 0 else (s[1], s[0])
        kX, kY = idx[xi], idx[1 - xi]
        TX = app(tau, X[i1:] + X[:i1])
        Yv = Y if sg == 1 else inv(Y)
        TYv = app(tau, Yv[j1:] + Yv[:j1])
        TYneed = TYv if sg == 1 else inv(TYv)          # what actual[kY] must equal before the product
        for k, T in ((kX, TX), (kY, TYneed)):
            w = conj_to(actual[k], T)
            if w is None:
                moves.append({'op': 'inv', 'i': k}); actual[k] = fred(inv(actual[k]))
                w = conj_to(actual[k], T)
            assert w is not None, ('conj failed', actual[k], T)
            if w:
                moves.append({'op': 'conj', 'i': k, 'w': w}); actual[k] = fred(w + actual[k] + inv(w))
        moves.append({'op': 'mul', 'i': kX, 'j': kY, 'side': 'R', 'sign': sg})
        actual[kX] = fred(actual[kX] + (actual[kY] if sg == 1 else inv(actual[kY])))
        # relabel: find sigma with {cr(sigma P), cr(sigma Y)} = {cr(A'), cr(B')}
        A2, B2 = t; nxt = None
        for sig in C.SYMS:
            a, b = rotclass(app(sig, Pw)), rotclass(app(sig, Y))
            if (a, b) == (rotclass(A2), rotclass(B2)): nxt = (sig, [kX, kY]); break
            if (a, b) == (rotclass(B2), rotclass(A2)): nxt = (sig, [kY, kX]); break
        assert nxt, ('relabel failed', t)
        sig, idx = nxt
        tau = compose(tau, minv(sig))
        assert rotclass(actual[idx[0]]) == rotclass(app(tau, A2)) and rotclass(actual[idx[1]]) == rotclass(app(tau, B2))
    A, B = chain[-1]
    tgt = [None, None]
    tgt[idx[0]] = P.red(app(tau, A)); tgt[idx[1]] = P.red(app(tau, B))
    for k in (0, 1):
        w = conj_to(actual[k], tgt[k])
        if w is None:
            moves.append({'op': 'inv', 'i': k}); actual[k] = fred(inv(actual[k])); w = conj_to(actual[k], tgt[k])
        if w:
            moves.append({'op': 'conj', 'i': k, 'w': w}); actual[k] = fred(w + actual[k] + inv(w))
    assert actual == tgt
    cert = {'start': ['xxxYYYY', 'xyxYXY'], 'generators': 'xy', 'moves': moves, 'target': tgt, 'stable': False,
            'comment': 'Round 34 levels: AK(3) ~AC %s (path of %d cyclic-product moves, %s)' % (tgt, len(chain) - 1, qpath)}
    json.dump(cert, open(outf, 'w'), indent=1)
    print('certificate: %d AC moves, target %s, final relabelling tau = %s' % (len(moves), tgt, tau))
if __name__ == '__main__':
    main()
