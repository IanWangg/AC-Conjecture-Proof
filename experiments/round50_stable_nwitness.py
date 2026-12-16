#!/usr/bin/env python3
"""Round 50 `stable` (research/round-50-stable.md, section 2.2): a single move that changes membership in Q_A5.

Input: the census directory of `round50_stable_runs.sh census` (Bing_c4.lo, Bing_c4.lo.q) and Round 48's Theorem D
verdicts on Bing's cascade survivors (Bing_c4.surv.lt, Bing_c4.surv.ver; `round48_stable_bdry.py`).  For the census
classes P with an A5-homomorphism whose boundary image is intransitive (quot50 field 6 > 0), in file order, it lists
the neighbours of P under the given move kinds with Round 32's Python engine (all_forward / inverse_moves, canon) and
stops at the first neighbour Q that is FREE by Theorem D.  Prints both canonical lines ("tw V code").

  python3 -B round50_stable_nwitness.py CENSUSDIR KINDS        (KINDS e.g. N  or  N,Ninv,L,Linv)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round34_stable_twist import decode  # noqa: E402
from round25_kingtv_core import Poly  # noqa: E402
from round32_stable_moves import canon, inverse_moves  # noqa: E402
from round32_stable_pathcheck import all_forward  # noqa: E402


def code_of(line):
    nums = []
    for t in line.split():
        if t.lstrip('-').isdigit():
            nums.append(int(t))
        else:
            break
    return nums


def poly(nums):
    V, partner, perm = decode(' '.join(map(str, nums[2:])))
    if perm and not isinstance(perm[0], dict):
        perm = [{s: t for s, t in zip(range(4), row) if t != -1} for row in perm]
    return Poly(V, partner, perm)


def flat(c):
    out = []
    for x in c:
        out.extend(x) if isinstance(x, tuple) else out.append(x)
    return tuple(out)


def main():
    cen, kinds = sys.argv[1], sys.argv[2].split(',')
    lo = open(os.path.join(cen, 'Bing_c4.lo')).read().splitlines()
    q = open(os.path.join(cen, 'Bing_c4.lo.q')).read().splitlines()
    surv = open(os.path.join(cen, 'Bing_c4.surv.lt')).read().splitlines()
    free = {}
    for l in open(os.path.join(cen, 'Bing_c4.surv.ver')):
        p = l.split()
        if p and p[-1] == 'FREE_THM_D':
            nm = code_of(surv[int(p[0]) - 1])
            free[tuple(nm[2:])] = nm[:2]
    for l, ql in zip(lo, q):
        f = ql.split()
        if int(f[5]) == 0:
            continue
        nm = code_of(l)
        assert flat(canon(poly(nm))) == tuple(nm[2:])
        P = poly(nm)
        for kind in kinds:
            nb = all_forward(P, kind) if kind in ('T', 'N', 'L') else [Q for _, Q in inverse_moves(P, kind)]
            for Q in nb:
                cq = flat(canon(Q))
                if cq in free:
                    print('# move %s: P (quot50: %s) -> Q (FREE by Theorem D)' % (kind, ' '.join(f[:10])))
                    print(' '.join(map(str, nm)))
                    print(' '.join(map(str, free[cq] + list(cq))))
                    return
    print('# no witness')


if __name__ == '__main__':
    main()
