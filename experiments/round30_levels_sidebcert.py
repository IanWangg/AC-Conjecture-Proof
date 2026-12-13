#!/usr/bin/env python3
"""Round 30 (levels): literal F2 certificate AK(3) ~AC (W c, v) for a side-B hit of
round30_levels_sideb.py (the AK(3) half of a Round 28/29 flip certificate; no side-A half needed).

Pipeline (Round 28/29 pieces, unchanged, imported from experiments/round29_levels_flipcert2.py):
  * chain_fixed_v (Lemma F1 chain W c -> b with v fixed) and queue_path (AK(3)'s free cap-CAP
    component, parent pointers);
  * the Lemma F1 part is made literal in the reducing direction and inverted move by move
    (flipcert2's method), the queue part is made literal from every signed image sigma(AK(3)).
  * a final CONJ makes the first coordinate literally red(W c) (not only its cyclic core).
Output: OUT.json (coordinator-ac-v1) with start sigma(AK(3)) and target (red(W c), v).
Usage: python3 -B experiments/round30_levels_sidebcert.py QUEUE CAP R W c v OUT.json [EXP]
"""
import importlib.util, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('fc2', os.path.join(HERE, 'round29_levels_flipcert2.py'))
F2C = importlib.util.module_from_spec(spec); spec.loader.exec_module(F2C)
FC, G = F2C.FC, F2C.G
inv, fr = F2C.inv, F2C.fr

def main():
    q, cap, R, W, c, v, out = sys.argv[1:8]
    exp = int(sys.argv[8]) if len(sys.argv) > 8 else 12
    assert W in {w[j:] + w[:j] for w in (R, inv(R)) for j in range(len(R))}
    upA = F2C.chain_fixed_v(W + c, v, exp)
    b = upA[-1]
    qp = F2C.queue_path(q, int(cap), b, v)
    hW, coreW = F2C.strip(W + c)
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
            a0 = F2C.align_word(p1[0], pair2[0], 0); a1 = F2C.align_word(p1[1], pair2[1], 1)
            if a0 is None or a1 is None: continue
            mv = m1 + a0 + a1
            if G.replay(start, mv) != list(pair2): continue
            mv = mv + F2C.invert(moves2)
            if G.replay(start, mv) == [coreW, v]:
                found = (sig, start, mv); break
        if found: break
    assert found, 'no signed start connects to the forward chain'
    sig, start, mv = found
    Wc = fr(W + c)
    if hW:
        mv = mv + [('conj', 0, hW)]
    assert G.replay(start, mv) == [Wc, v], (G.replay(start, mv), Wc)
    FC.write_cert(out, start, [Wc, v], mv, 'Round 30 levels: %s ~AC (W c, v) in F2 (R=%s W=%s c=%s v=%s, sigma=%s; '
                  'Lemma F1 part inverted as in round29_levels_flipcert2.py)' % (start, R, W, c, v, sig))
    print('sig', sig, 'start', start, 'moves', len(mv), 'target', [Wc, v], '->', out)

if __name__ == '__main__':
    main()
