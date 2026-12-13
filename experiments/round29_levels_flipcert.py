#!/usr/bin/env python3
"""Round 29 (levels): full round24-quotient-ac-v1 certificate for an m = 2 flip witness (R, W, c, v).

Pipeline (all pieces from Rounds 27/28, unchanged; only the output names differ):
  1. experiments/round28_towers_flipcert.py QUEUE CAP R W c v EXP PREFIX
       -> PREFIX_A.path  AK(3) -> (W c, v)      (queue path of AK(3)'s free component + Lemma F1 chain)
       -> PREFIX_B.path  (W^-1 c, v) -> basis   (Lemma F1 chain + BFS)
     both re-verified step by step there.
  2. literal F2 certificates (coordinator-ac-v1) from the two paths, with the step function of
     experiments/round27_cokernel_bg_cert.py (exactly as experiments/round28_towers_cert.py does); for
     path A every signed letter image sigma(AK(3)) is tried as literal start, and the one whose literal
     endpoint is (W c, v) up to rotation/inversion of each coordinate is kept;
  3. experiments/round28_towers_flipq.py R W c v SIG CERT_A CERT_B OUT, with SIG the composition of
     Round 27 CokernelAutCert moves realising sigma (identity = invx+invx).
Outputs: OUTDIR/round29_levels_<TAG>_flipA.json, _flipB.json, _m2.json.
Usage: python3 -B experiments/round29_levels_flipcert.py QUEUE CAP R W c v TAG OUTDIR [EXP]
"""
import importlib.util
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, file))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


B = load('bgcert', 'round27_cokernel_bg_cert.py')
C = load('census', 'round27_cokernel_coord_census.py')
P, G = B.P, B.G
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def inv(w):
    return ''.join(INV[ch] for ch in reversed(w))


def fr(w):
    st = []
    for ch in w:
        if st and st[-1] == INV[ch]:
            st.pop()
        else:
            st.append(ch)
    return ''.join(st)


def cyc(w):
    w = fr(w)
    while len(w) > 1 and w[0] == INV[w[-1]]:
        w = w[1:-1]
    return w


def same_cyclic(a, b):
    a, b = cyc(a), cyc(b)
    if len(a) != len(b):
        return False
    return b in a + a or inv(b) in a + a


def literal(chain, start, target=None):
    pair = list(start)
    if P.canon_pair(*pair) != P.canon_pair(*chain[0]):
        return None
    moves = []
    for st in chain[1:]:
        mv = B.step(pair, P.canon_pair(*st))
        pair = G.replay(pair, mv)
        assert P.canon_pair(*pair) == P.canon_pair(*st)
        moves += mv
    assert G.replay(start, moves) == pair
    if target is not None and C.canon(pair[0]) != C.canon(target):
        assert C.canon(pair[1]) == C.canon(target)
        moves += G.swap_moves(pair[0], pair[1])
        pair = G.replay(start, moves)
    return pair, moves


def write_cert(path, start, pair, moves, note):
    cert = {'format': 'coordinator-ac-v1', 'start': list(start), 'generators': 'xy',
            'moves': [({'op': 'inv', 'i': m[1]} if m[0] == 'inv' else
                       {'op': 'mul', 'i': m[1], 'j': m[2], 'side': 'R', 'sign': 1} if m[0] == 'mul' else
                       {'op': 'conj', 'i': m[1], 'w': m[2]}) for m in moves],
            'target': list(pair), 'stable': False, 'note': note}
    json.dump(cert, open(path, 'w'), indent=0)


LET = {'swap': {'x': 'y', 'X': 'Y', 'y': 'x', 'Y': 'X'}, 'invx': {'x': 'X', 'X': 'x', 'y': 'y', 'Y': 'Y'},
       'invy': {'x': 'x', 'X': 'X', 'y': 'Y', 'Y': 'y'}}
SIGS = ['invx+invx', 'invx', 'invy', 'swap', 'invx+invy', 'swap+invx', 'swap+invy', 'invx+swap', 'invy+swap',
        'invx+invy+swap', 'swap+invx+invy']


def sig_map(sig):
    mu = {ch: ch for ch in 'xXyY'}
    for sg in sig.split('+'):
        mu = {ch: mu[LET[sg][ch]] for ch in 'xXyY'}
    return mu


def main():
    q, cap, R, W, c, v, tag, outdir = sys.argv[1:9]
    exp = sys.argv[9] if len(sys.argv) > 9 else '12'
    prefix = os.path.join(outdir, 'r29_' + tag)
    subprocess.run([sys.executable, '-B', os.path.join(HERE, 'round28_towers_flipcert.py'), q, cap, R, W, c, v,
                    exp, prefix], check=True)
    chA = [tuple(l.split()[:2]) for l in open(prefix + '_A.path') if l.startswith('   ')]
    chB = [tuple(l.split()[:2]) for l in open(prefix + '_B.path') if l.startswith('   ')]
    ak3 = ['xxxYYYY', 'xyxYXY']
    Wc = fr(W + c)
    found = None
    for sig in SIGS:
        mu = sig_map(sig)
        start = [''.join(mu[ch] for ch in w) for w in ak3]
        res = literal(chA, start)
        if res is None:
            continue
        pair, moves = res
        if same_cyclic(pair[0], Wc) and same_cyclic(pair[1], v):
            found = (sig, start, pair, moves)
            break
        if same_cyclic(pair[1], Wc) and same_cyclic(pair[0], v):
            moves = moves + G.swap_moves(pair[0], pair[1])
            pair = G.replay(start, moves)
            found = (sig, start, pair, moves)
            break
    assert found, 'no signed start gives the literal endpoint (Wc, v)'
    sig, startA, pairA, movesA = found
    certA = os.path.join(outdir, 'round29_levels_%s_flipA.json' % tag)
    write_cert(certA, startA, pairA, movesA, 'Round 29 levels: %s ~AC (W c, v) in F2 (W=%s c=%s v=%s)' % (startA, W, c, v))
    b0 = fr(inv(W) + c)
    last = chB[-1]
    target = last[0] if len(last[0]) == 1 else last[1]
    # b0 = h core h^-1 with core = cyc(b0); path B starts at (core, v): one CONJ move by h^-1 first
    h, core = '', b0
    while len(core) > 1 and core[0] == INV[core[-1]]:
        h += core[0]
        core = core[1:-1]
    pre = [('conj', 0, inv(h))] if h else []
    assert G.replay([b0, v], pre) == [core, v]
    resB = literal(chB, [core, v], target)
    assert resB is not None, 'path B does not start at (W^-1 c, v)'
    pairB, movesB = resB
    movesB = pre + movesB
    assert G.replay([b0, v], movesB) == pairB
    certB = os.path.join(outdir, 'round29_levels_%s_flipB.json' % tag)
    write_cert(certB, [b0, v], pairB, movesB, 'Round 29 levels: (W^-1 c, v) ~AC basis in F2 (W=%s c=%s v=%s)' % (W, c, v))
    out = os.path.join(outdir, 'round29_levels_%s_m2.json' % tag)
    subprocess.run([sys.executable, '-B', os.path.join(HERE, 'round28_towers_flipq.py'), R, W, c, v, sig, certA, certB, out],
                   check=True)
    print('sig', sig, 'A moves', len(movesA), 'B moves', len(movesB), '->', out)


if __name__ == '__main__':
    main()
