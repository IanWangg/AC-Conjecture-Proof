#!/usr/bin/env python3
"""Round 55 en (research/round-55-en.md §3): the Fox level-3 test of round55_en_foxlevel3.py for a presentation with
several relators, G = <x, y | W_1, ..., W_r> (here: the doubled group G-bar_{W1} = <x, y | W1, nu W1>).
Q = G / K'K^l for a finite quotient M of G (permutations m_x, m_y) is mu(F) / (1, R.gradW_1 + ... + R.gradW_r): the
proof of round55_en_foxlevel3.py applies verbatim (the normal closure of {W_i} maps onto the sum of the R-spans).
usage: round55_en_fox3bar.py W1,W2,... s t1,t2,... BASES primes [maxM]   (BASES: lines '... x [..] y [..]')
prints 'FOX3BAR base i deg d |M| n l l dimA k sep n STRING' ('K' = separated in Q, 'M' = in M, '-' = not)."""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import round55_en_foxlevel3 as F

def level3_multi(Ws, s, ts, gx, gy, l):
    cl = F.closure(gx, gy)
    if cl is None: return None
    elts, idx, word = cl
    Rg = F.Ring(elts, idx, l); n = Rg.n
    RW = []
    for W in Ws:
        mW, gW = F.mu(W, Rg, gx, gy)
        assert mW == idx[tuple(range(len(gx)))], 'relator does not die in M'
        RW += [Rg.lmul(g, gW[:n]) + Rg.lmul(g, gW[n:]) for g in range(n)]
    Z = F.nullspace_Z(Rg, gx, gy)
    bRW = F.rowreduce(RW, l); dimA = len(F.rowreduce(Z + RW, l)) - len(bRW)
    ug = {g: F.mu(word[elts[g]], Rg, gx, gy)[1] for g in range(n)}
    res = ''
    sinv = ''.join(c.swapcase() for c in reversed(s))
    data_s = [F.mu(s, Rg, gx, gy), F.mu(sinv, Rg, gx, gy)]
    for t in ts:
        mt, vt = F.mu(t, Rg, gx, gy)
        conj_any = False; inM = False
        for ms, vs in data_s:
            gs = [g for g in range(n) if Rg.mul[Rg.mul[g][mt]][idx[F.pinv(elts[g])]] == ms]
            if not gs: continue
            inM = True
            one_minus = lambda v: [(a - b) % l for a, b in zip(v, Rg.lmul(ms, v[:n]) + Rg.lmul(ms, v[n:]))]
            basis = F.rowreduce([one_minus(z) for z in Z] + RW, l)
            for g in gs:
                gv = Rg.lmul(g, vt[:n]) + Rg.lmul(g, vt[n:])
                D = [(a - b - c) % l for a, b, c in zip(vs, gv, one_minus(ug[g]))]
                if F.inspan(basis, D, l): conj_any = True; break
            if conj_any: break
        res += 'M' if not inM else ('-' if conj_any else 'K')
    return n, dimA, res

if __name__ == '__main__':
    Ws, s, ts = sys.argv[1].split(','), sys.argv[2], sys.argv[3].split(',')
    txt = open(sys.argv[4]).read().replace('\\\n', '').replace('\n', ' ')
    primes = [int(p) for p in sys.argv[5].split(',')]
    F.MAXM = int(sys.argv[6]) if len(sys.argv) > 6 else 200
    bases = re.findall(r'\bx\s*\[([^\]]*)\]\s*y\s*\[([^\]]*)\]', txt)
    for bi, (xs, ys) in enumerate(bases):
        gx = tuple(int(v) for v in xs.split(',')); gy = tuple(int(v) for v in ys.split(','))
        for l in primes:
            r = level3_multi(Ws, s, ts, gx, gy, l)
            if r is None: print('FOX3BAR base', bi, 'deg', len(gx), '|M| >', F.MAXM, 'skipped'); break
            n, dimA, res = r
            print('FOX3BAR base', bi, 'deg', len(gx), '|M|', n, 'l', l, 'dimA', dimA, 'sep',
                  sum(c in 'KM' for c in res), res, flush=True)
