#!/usr/bin/env python3
"""Round 56 en (research/round-56-en.md §1.2): defining-characteristic components.  For SL(2, p)-representations (A, B) of
G (SL2 lines of round56_en_sl2lift.g), the base is the matrix group <A, B> <= SL(2, p) and the modules are the symmetric
powers Sym^k (k = 1 .. p-1; irreducible for SL(2, p)), tested by round56_en_twfox.test (level 3), optionally level 4 over
the level-3 extension of one Sym^k (--lev4).
usage: round56_en_symtest.py W1[,W2..] s t1,t2,.. SL2FILE [CERTOUT] [--lev4 K] [--maxbase N]"""
import sys, re
import numpy as np
sys.path.insert(0, '/home/user/ac-conjecture-proof/experiments')
from round56_en_twfox import Base, test, Rep
from math import comb

def sym(g, k, p):
    """Sym^k of a 2x2 matrix (row-vector convention): row i = coefficients of (e1 g)^(k-i) (e2 g)^i"""
    a, b, c, d = int(g[0, 0]), int(g[0, 1]), int(g[1, 0]), int(g[1, 1])
    S = np.zeros((k + 1, k + 1), dtype=np.int64)
    for i in range(k + 1):
        # (a e1 + b e2)^(k-i) (c e1 + d e2)^i ; coefficient of e1^(k-j) e2^j
        P = np.zeros(k + 1, dtype=np.int64)
        for u in range(k - i + 1):           # e2-power from first factor
            cu = comb(k - i, u) * pow(a, k - i - u, p) * pow(b, u, p)
            for v in range(i + 1):
                cv = comb(i, v) * pow(c, i - v, p) * pow(d, v, p)
                P[u + v] = (P[u + v] + cu * cv) % p
        S[i] = P % p
    return S

if __name__ == '__main__':
    args = sys.argv[1:]; opts = {}
    for k in ('--lev4', '--maxbase'):
        if k in args: i = args.index(k); opts[k] = args[i + 1]; del args[i:i + 2]
    Ws, s, ts = args[0].split(','), args[1], args[2].split(',')
    certout = args[4] if len(args) > 4 else None
    maxbase = int(opts.get('--maxbase', 300000))
    for li, ln in enumerate(open(args[3])):
        f = ln.split()
        if not f or f[0] != 'SL2': continue
        p = int(f[1]); nums = [int(v) for v in re.findall(r'\d+', ln.split(None, 2)[2])][:8]
        A = np.array(nums[:4], dtype=np.int64).reshape(2, 2); B = np.array(nums[4:8], dtype=np.int64).reshape(2, 2)
        mods = [('sym%d' % k, p, k + 1, sym(A, k, p), sym(B, k, p)) for k in range(1, p)]
        if '--lev4' not in opts:
            test(Ws, s, ts, Base([('mat', p, A, B)]), mods, maxbase, certout, 'SL2_%d_line%d' % (p, li))
        else:
            from round56_en_twfox import nullspace, rank
            for k in [int(v) for v in opts['--lev4'].split(',')]:
                X, Y = sym(A, k, p), sym(B, k, p); rep = Rep(X, Y, p); r = rep.h1(Ws)
                if r is None or r[0] == 0: print('  Sym^%d: no H1' % k); continue
                h, N, Nc = r; d = k + 1; D = d + h
                MX = np.zeros((D, D), dtype=np.int64); MY = np.zeros((D, D), dtype=np.int64)
                MX[:d, :d] = X; MY[:d, :d] = Y; MX[:d, d:] = Nc[:d, :]; MY[:d, d:] = Nc[d:, :]
                MX[d:, d:] = np.eye(h, dtype=np.int64); MY[d:, d:] = np.eye(h, dtype=np.int64)
                test(Ws, s, ts, Base([('mat', p, A, B), ('mat', p, MX % p, MY % p)]), mods + [('L4sym%d' % k, p, D, MX % p, MY % p)],
                     maxbase, certout, 'SL2_%d_line%d_lev4_sym%d' % (p, li, k))
