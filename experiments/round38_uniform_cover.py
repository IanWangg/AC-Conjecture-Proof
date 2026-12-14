#!/usr/bin/env python3
"""Round 38, track uniform: K-uniform separation by the q-block models of shapes 0, 8, 15 (Lemma L, symbolic), with a
direct check for small K.

For each shape and model: the relator is killed for every block length s >= w + 2R + 1 (Lemma L, Model.kills_all); each
partner template gets its exact cycle type as a function of s (Model.lemmaL_cycles: lengths c*s + delta); an observed
pair template is separated for every K >= K1 when the two affine cycle types differ for every s >= s1 = K1 + d
(sep_from).  Below the Lemma L bound the script evaluates the finite model directly (3 <= K < K1, relator and cycle types).
Usage: python3 experiments/round38_uniform_cover.py > results/round38_uniform_models.txt
"""
import os, sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
argv = sys.argv[:]
sys.argv = [argv[0]]
src = open(os.path.join(HERE, 'round38_uniform_models.py')).read().split("if __name__")[0]
G = {'__file__': os.path.join(HERE, 'round38_uniform_models.py'), '__name__': 'm'}
exec(src, G)
sys.argv = argv
Model, frame_words, best_rotation, sums, sep_from, ctype, prefR = (G[k] for k in (
    'Model', 'frame_words', 'best_rotation', 'sums', 'sep_from', 'ctype', 'prefR'))

MODELS = {
    0: [Model(2, 0, [1], 1, [1, 2, 0], 'S0')],
    8: [Model(4, 0, [0, 1], 0, [0, 3, 6, 1, 2, 7, 4, 5], 'S8a'), Model(4, 0, [0, 1], 0, [0, 3, 4, 1, 6, 7, 2, 5], 'S8b')],
    15: [Model(4, 1, [0, 1], 0, [2, 5, 0, 1, 6, 3, 4, 7], 'S15a'), Model(4, 1, [0, 1], 0, [4, 1, 6, 5, 0, 7, 2, 3], 'S15b')],
}


def describe(M):
    pts = M.supp
    return ', '.join('%s->%s' % (p, M.tau[p]) for p in pts if M.tau[p] != p)


def main():
    print('# Round 38, track uniform: python3 experiments/round38_uniform_cover.py')
    for si, models in MODELS.items():
        sh, rel_tok, temps, cases, bad = frame_words(si)
        assert len(rel_tok) == 1 and bad == 0
        Wt = list(rel_tok)[0]
        pairs = Counter((min(a, b), max(a, b)) for K, a, b, c in cases)
        print('#')
        print('# shape %d: %s; relator in the shape frame (tokens, z = x^K): %s; %d cases, %d partner templates, %d pair templates'
              % (si, sh, Wt, len(cases), len(temps), len(pairs)))
        covered = {}
        for M in models:
            W = best_rotation(Wt, M.d)
            ok = M.kills_all(W)
            s_rel = M.w + 2 * prefR(W, M.d) + 1
            print('MODEL %s: q=%d d=%d O=%s f=%d, t: %s; block length s = K + d; relator %s killed for all s >= %d: %s'
                  % (M.name, M.q, M.d, M.O, M.f, describe(M), W, s_rel, ok))
            if not ok:
                continue
            cl = {}
            for t in sorted(temps, key=lambda t: (len(t), t)):
                tw = best_rotation(t, M.d)
                zs, e = sums(tw, M.d)
                if zs != 0 or abs(e) != 1:
                    cl[t] = None
                    print('  TEMPLATE %-30s skipped (z-sum %d, x-sum %d)' % (t, zs, e))
                    continue
                cyc, s0 = M.lemmaL_cycles(tw)
                cl[t] = (cyc, s0)
                print('  TEMPLATE %-30s cycles %s (lengths c*s+delta) for all s >= %d' % (t, sorted(cyc), s0))
            for (a, b), n in sorted(pairs.items()):
                if cl.get(a) is None or cl.get(b) is None:
                    continue
                r = sep_from(cl[a][0], cl[b][0], max(cl[a][1], cl[b][1]))
                if r is not None and (a, b) not in covered:
                    covered[(a, b)] = (M, r)
            # direct check below the Lemma L bound
            K1 = max([s_rel] + [r for (m, r) in covered.values() if m is M]) - M.d
            dev = []
            for K in range(3, K1 + 1):
                s = K + M.d
                if M.finite(s) is None:
                    dev.append('K=%d: support points collide' % K)
                    continue
                if not M.kills_direct(W, s):
                    dev.append('K=%d: relator not killed' % K)
                    continue
                for (a, b), (m, r) in covered.items():
                    if m is not M:
                        continue
                    ca = ctype(M.ev(best_rotation(a, M.d), s))
                    cb = ctype(M.ev(best_rotation(b, M.d), s))
                    if ca == cb:
                        dev.append('K=%d: %s / %s same cycle type %s' % (K, a, b, ca))
            print('  direct check 3 <= K <= %d (Lemma L bound for the pairs this model covers): %d exceptions%s'
                  % (K1, len(dev), (': ' + '; '.join(dev[:12]) + (' ...' if len(dev) > 12 else '')) if dev else ''))
        ncov = sum(pairs[p] for p in covered)
        print('COVER shape %d: %d / %d pair templates (%d / %d cases) separated for every K >= K1 (per pair below):'
              % (si, len(covered), len(pairs), ncov, len(cases)))
        for (a, b), (M, r) in sorted(covered.items(), key=lambda kv: (kv[1][0].name, kv[0])):
            print('  PAIR %-28s %-28s cases=%-3d by %s for every K >= %d' % (a, b, pairs[(a, b)], M.name, r - M.d))
        for p in sorted(pairs):
            if p not in covered:
                print('  UNCOVERED %-28s %-28s cases=%d' % (p[0], p[1], pairs[p]))


if __name__ == '__main__':
    main()
