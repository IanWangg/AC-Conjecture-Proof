#!/usr/bin/env python3
"""Round 24 (chirality track): turn an orbit-graph coincidence into a strict AC certificate.

Input: the output of round24_chirality_orbitgraph.cpp run with --explain K.  Every block

    CHAINHIT [[a,b],[c,d]]
    PATH1
    EDGE Kp0 Kp1 | R0 R1 | t i j sg | S0 S1 | Kc0 Kc1      (tree path to orbit O, then the
    ...                                                    closing edge O -> O')
    PATH2
    EDGE ...                                              (tree path to O')
    ENDCHAIN

describes two chains of orbit-graph edges from the source orbit to the same orbit O'.  Each edge
says: the Whitehead-ball representative R of the orbit with canonical key Kp, the cyclic
product (relator t of R times the rotation j of the other relator, sign sg, after rotating
relator t by i), the product state S and the canonical key Kc of S.

Everything is recomputed here independently of the C++ code (Python Whitehead canonical
forms of round24_chirality_tools.py, with explicit automorphisms as word maps):

  gamma_0 = alpha_0^{-1} (alpha_0(U) =_Sigma K_0);  for each edge, phi = gamma o alpha_R
  (alpha_R(R) =_Sigma Kp) maps R to gamma(Kp) up to Sigma, the transported cyclic product
  phi(R) -> phi(S) is performed with strict moves, and gamma' = phi o alpha_S^{-1}.

PATH1 ends at gamma_1(K'), PATH2 (started at U) at gamma_2(K').  With h = gamma_1 gamma_2^{-1}
(explicit automorphism) the certificate is: PATH1 from U, then (PATH2 started at h(U), i.e.
transported by h) in reverse.  It ends exactly at h(U) (relator order of U), so
round24_chirality_verify.py CERT --aut h(x) h(y) checks h in S^(U).

Usage:
  python3 round24_chirality_orbitpath.py ORBG_OUTPUT SOURCE_W1,SOURCE_W2 OUTPREFIX [--max K]
writes OUTPREFIX_<k>.json for each chain and prints a summary line per certificate.
"""
import os
import sys
import json

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round24_chirality_tools import (INV, red, cred, inv, canon_pair, apply, compose,  # noqa: E402
                                     aut_canon_pair, matrix, Cert, ID)


def conj_info(w):
    n = len(w)
    i = 0
    while n - 2 * i >= 2 and w[i] == INV[w[n - 1 - i]]:
        i += 1
    return w[:i], w[i:n - i]


def adjust(c, targets):
    """conjugate / invert the relators of c so that c.r[idx[k]] == targets[k]; return idx"""
    idx = [None, None]
    used = set()
    for k, T in enumerate(targets):
        T = red(T)
        pT, cT = conj_info(T)
        for m in (0, 1):
            if m in used:
                continue
            for flip in (False, True):
                u = inv(c.r[m]) if flip else c.r[m]
                pu, cu = conj_info(u)
                if len(cu) != len(cT):
                    continue
                rot = None
                for kk in range(max(1, len(cu))):
                    if cu[kk:] + cu[:kk] == cT:
                        rot = kk
                        break
                if rot is None:
                    continue
                if flip:
                    c.invert(m)
                c.conj_word(m, red(pT + inv(cu[:rot]) + inv(pu)))
                assert c.r[m] == T, (c.r[m], T)
                idx[k] = m
                used.add(m)
                break
            if idx[k] is not None:
                break
        if idx[k] is None:
            raise ValueError('relator not matched: %s' % T)
    return idx


def ac_swap(c):
    """(a, b) -> (b, a) by strict AC moves"""
    a = c.r[0]
    c.multiply(0)
    c.invert(0)
    c.multiply(1)
    c.invert(0)
    c.multiply(0)
    c.conj_word(0, inv(a))
    c.invert(1)


def parse_blocks(path):
    blocks = []
    cur = None
    mode = None
    for line in open(path):
        line = line.strip()
        if line.startswith('CHAINHIT'):
            cur = {'matrix': line.split(None, 1)[1], 'P1': [], 'P2': []}
        elif line == 'PATH1':
            mode = 'P1'
        elif line == 'PATH2':
            mode = 'P2'
        elif line == 'ENDCHAIN':
            blocks.append(cur)
            cur = None
        elif line.startswith('EDGE') and cur is not None:
            parts = [p.split() for p in line[4:].split('|')]
            e = {'Kp': tuple(parts[0]), 'R': tuple(parts[1]), 'move': tuple(map(int, parts[2])),
                 'S': tuple(parts[3]), 'Kc': tuple(parts[4])}
            cur[mode].append(e)
    return blocks


def run_chain(edges, src, psi, psii):
    c = Cert(red(apply(psi, src[0])), red(apply(psi, src[1])))
    K0, a0, a0i = aut_canon_pair(cred(src[0]), cred(src[1]))
    if edges:
        assert K0 == edges[0]['Kp'], (K0, edges[0]['Kp'])
    g, gi = compose(psi, a0i), compose(a0, psii)
    for e in edges:
        R = e['R']
        KR, aR, aRi = aut_canon_pair(*R)
        assert KR == e['Kp'], (KR, e['Kp'])
        phi, phii = compose(g, aR), compose(aRi, gi)
        idx = adjust(c, (apply(phi, R[0]), apply(phi, R[1])))
        t, i, j, sg = e['move']
        A, B = R[t], R[1 - t]
        ia, ib = idx[t], idx[1 - t]
        Bs = B if sg == 0 else inv(B)
        prod = cred(A[i:] + A[:i] + Bs[j:] + Bs[:j])
        assert prod == e['S'][0] and B == e['S'][1], (prod, e['S'])
        c.conj_word(ia, inv(apply(phi, A[:i])))
        if sg == 1:
            c.invert(ib)
        c.conj_word(ib, inv(apply(phi, Bs[:j])))
        c.multiply(ia)
        assert c.r[ia] == red(apply(phi, A[i:] + A[:i] + Bs[j:] + Bs[:j]))
        KS, aS, aSi = aut_canon_pair(*e['S'])
        assert KS == e['Kc'], (KS, e['Kc'])
        g, gi = compose(phi, aSi), compose(aS, phii)
    return c, g, gi


def build(block, src):
    c1, g1, g1i = run_chain(block['P1'], src, ID, ID)
    _, gB, gBi = run_chain(block['P2'], src, ID, ID)
    h, hi = compose(g1, gBi), compose(gB, g1i)
    assert compose(h, hi) == ID and compose(hi, h) == ID
    M = matrix(h)
    c2, g2, _ = run_chain(block['P2'], src, h, hi)
    assert g2 == g1
    idx = adjust(c1, c2.r)
    if idx == [1, 0]:
        ac_swap(c1)
    assert c1.r == c2.r
    for m in reversed(c2.moves):
        if m['op'] == 'invert':
            c1.invert(m['i'])
        elif m['op'] == 'conjugate':
            c1.conj(m['i'], INV[m['g']])
        elif m['op'] == 'multiply':
            c1.invert(m['j'])
            c1.multiply(m['i'])
            c1.invert(m['j'])
        else:
            raise ValueError(m)
    target = [red(apply(h, src[0])), red(apply(h, src[1]))]
    assert c1.r == target, (c1.r, target)
    return c1, h, M


def main(argv):
    if len(argv) < 3:
        print(__doc__)
        return 1
    blocks = parse_blocks(argv[0])
    src = tuple(argv[1].split(','))
    prefix = argv[2]
    kmax = int(argv[argv.index('--max') + 1]) if '--max' in argv else len(blocks)
    for k, b in enumerate(blocks[:kmax]):
        c, h, M = build(b, src)
        desc = ('Round 24 chirality: orbit-graph coincidence (round24_chirality_orbitgraph.cpp, '
                'rebuilt by round24_chirality_orbitpath.py). Source U = (%s, %s); ends exactly at h(U) '
                'for h = (x -> %s, y -> %s), matrix %s (engine reported %s).'
                % (src[0], src[1], h[0], h[1], M, b['matrix']))
        js = c.as_json(desc)
        js['automorphism'] = {'x': h[0], 'y': h[1], 'matrix': M}
        fn = '%s_%d.json' % (prefix, k)
        with open(fn, 'w') as f:
            json.dump(js, f)
        print(json.dumps({'file': fn, 'matrix': M, 'engine_matrix': b['matrix'], 'moves': len(c.moves),
                          'peak': c.peak, 'h': list(h), 'edges': [len(b['P1']), len(b['P2'])]}))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
