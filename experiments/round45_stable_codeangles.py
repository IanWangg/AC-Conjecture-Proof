#!/usr/bin/env python3
"""Round 45 `stable` (research/round-45-stable.md, section 2.3): pi-angle structures for special polyhedra given by
the programme's canonical codes (lines "tw V [status] code", status T/U/N, e.g. the output of round41_stable_enumtw.cpp, band44
dumps; the code is decoded as in round38_stable_freecheck.decode: c[0] = V, 12 invariant entries, then 5 entries per
half-edge: partner vertex, partner slot, images of the other three slots).

Per class: cells and twisting by Round 44's tracer (round44_stable_angles.cells); the twist count must equal the line's
tw; then the uniform assignment, the monogon-forced assignment and the feasibility-only exact LP of
round45_stable_fqwangles (UNIFORM[_STRICT] / FORCED / FEAS / NONE, NONE with an exactly re-checked Farkas
certificate).

  python3 -B round45_stable_codeangles.py LT [--status T] [--farkas] [--taut01]
--taut01: for all-twisted classes also decide the existence of a 0/1 structure (round45_stable_taut01.search).
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import round44_stable_angles as ang  # noqa: E402
import round45_stable_fqwangles as fa  # noqa: E402
import round45_stable_taut01 as t01  # noqa: E402


def decode(code):
    c = [int(x) for x in code.split()]
    V = c[0]
    partner = [-1] * (4 * V)
    perm = [[None] * 4 for _ in range(4 * V)]
    for i in range(V):
        for l in range(4):
            b = 13 + (4 * i + l) * 5
            partner[4 * i + l] = 4 * c[b] + c[b + 1]
            perm[4 * i + l][l] = c[b + 1]
            others = [t for t in range(4) if t != l]
            for j, t in enumerate(others):
                perm[4 * i + l][t] = c[b + 2 + j]
    assert len(c) == 13 + 20 * V
    for h in range(4 * V):
        assert sorted(perm[h]) == [0, 1, 2, 3]
        assert partner[partner[h]] == h
    return V, partner, perm


def main():
    fn = sys.argv[1]
    want = sys.argv[sys.argv.index('--status') + 1] if '--status' in sys.argv else None
    farkas = '--farkas' in sys.argv
    tally = {}
    for k, line in enumerate(open(fn)):
        f = line.split()
        if not f:
            continue
        tw0 = int(f[0])
        if f[2] in ('T', 'U', 'N'):
            if want is not None and f[2] != want:
                continue
            code = ' '.join(f[3:])
        else:
            code = ' '.join(f[2:])
        V, partner, perm = decode(code)
        cl = ang.cells(V, partner, perm)
        tw = sum(1 for _, t in cl if t)
        assert tw == tw0 and len(cl) == V + 1, (k, tw, tw0, len(cl))
        mono = sum(1 for c, t in cl if len(c) == 1)
        bi = sum(1 for c, t in cl if len(c) == 2)
        ok, strict, sl = fa.uniform(V, cl)
        extra = ''
        if ok:
            verdict = 'UNIFORM_STRICT' if strict else 'UNIFORM'
        elif fa.forced(V, cl):
            verdict = 'FORCED'
        else:
            verdict, sol = fa.solve_feas(V, cl)
            if verdict == 'NONE':
                extra = ' farkas=ok'
                if farkas:
                    extra += ' y=%s z=%s' % (','.join(map(str, sol[1])), ','.join(map(str, sol[2])))
        lens = sorted(len(c) for c, _ in cl)
        if '--taut01' in sys.argv and tw == V + 1:
            cells = [c for c, _ in cl]
            pick = t01.search(V, cells)
            assert pick is None or t01.check(V, cells, pick)
            extra += ' taut01=%s' % ('Y' if pick is not None else 'N')
        print("line%d V=%d tw=%d %s%s short=%d/%d lens=%s" % (k + 1, V, tw, verdict, extra, mono, bi,
                                                             ','.join(map(str, lens))), flush=True)
        tally[(V, tw, verdict)] = tally.get((V, tw, verdict), 0) + 1
    for kk in sorted(tally):
        print('# (V, tw) = (%d, %d): %s %d' % (kk[0], kk[1], kk[2], tally[kk]))


if __name__ == '__main__':
    main()
