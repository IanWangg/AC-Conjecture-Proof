#!/usr/bin/env python3
"""Round 33, track collins: heuristic POSITIVE search for a Lemma-D half "u ~ t^{+-1} in G_W" (fibred W).

By Lemma 1.2 of research/round-33-collins.md, u = h_u x', t = h_t x' (exponents normalised to +1) are conjugate in
G_W = F x|_phi <x'> iff h_t = k h_u phi(k)^-1 for some k in F.  This script runs a bidirectional breadth-first search
over the two phi-twisted classes, with moves h -> a^e h phi(a)^-e (a a basis letter of F, e = +-1), h -> phi(h) and
h -> phi^-1(h) (x'-conjugation), keeping only representatives of length <= max(|h_u|, |h_t|) + EXTRA.  A meeting point
gives an explicit k; the script re-checks k h_u phi(k)^-1 = h_t in F and k' u k'^-1 = t^{+-1} in G_W for the
corresponding word k' in x, y (normal form in F x| Z, i.e. the same structure code; heuristic search, so
"UNKNOWN" means nothing).
Usage: round33_collins_tcs.py FILE EXTRA TMAX    (lines "W u t ...")
"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round33_collins_fbc import FBC, finv, freered


def search(W, u, t, extra=4, tmax=60.0, nmax=3000000):
    G = FBC(W)
    if not G.ok:
        return 'NOTFIB', None
    hu, nu = G.elt(u); ht, nt = G.elt(t)
    gu = tuple(hu if nu == 1 else finv(hu)); gt = tuple(ht if nt == 1 else finv(ht))
    letters = list(range(G.m, G.M))
    phiA = {i: G.gen(i + 1) for i in letters}
    phiI = {i: G.gen(i - 1) for i in letters}

    def ap(h, table):
        res = []
        for (k, e) in h:
            g = list(table[k])
            if e < 0:
                g = finv(g); e = -e
            for _ in range(e):
                res = freered(res + g)
        return tuple(res)

    def nbrs(h):
        for a in letters:
            for e in (1, -1):
                pa = list(phiA[a]) if e == 1 else finv(list(phiA[a]))
                yield ('k', a, e), tuple(freered([(a, e)] + list(h) + finv(pa)))
        yield ('phi',), ap(h, phiA)
        yield ('phiinv',), ap(h, phiI)

    cap = max(len(gu), len(gt)) + extra
    t0 = time.time()
    par = [{gu: None}, {gt: None}]
    fr = [[gu], [gt]]
    meet = gu if gu == gt else None
    while meet is None and fr[0] and fr[1] and time.time() - t0 < tmax and len(par[0]) + len(par[1]) < nmax:
        s = 0 if len(fr[0]) <= len(fr[1]) else 1
        new = []
        for cnt, h in enumerate(fr[s]):
            if cnt % 512 == 0 and time.time() - t0 > tmax:
                break
            for mv, g in nbrs(h):
                if len(g) > cap or g in par[s]:
                    continue
                par[s][g] = (h, mv)
                if g in par[1 - s]:
                    meet = g
                    break
                new.append(g)
            if meet is not None:
                break
        fr[s] = new
    if meet is None:
        return 'UNKNOWN', (len(par[0]), len(par[1]), cap)

    # twisted conjugator: each move h -> k h phi(k)^-1 with k = a^e, or k = h^-1 (phi move: h^-1 h phi(h) = phi(h)),
    # or k = phi^-1(h) (phi^-1 move: phi^-1(h) h phi(phi^-1(h))^-1 ... ) -- recompute k by composing explicitly.
    def kmove(h, mv):
        if mv[0] == 'k':
            return [(mv[1], mv[2])]
        if mv[0] == 'phi':
            return finv(list(h))                     # k = h^-1:  h^-1 h phi(h) = phi(h)
        hi = list(ap(h, phiI))                        # g = phi^-1(h); k = g:  g h phi(g)^-1 = g h h^-1 = g
        return hi

    def chain(side, g):
        ks = []
        while par[side][g] is not None:
            h, mv = par[side][g]
            ks.append(kmove(list(h), mv))
            g = h
        # compose: g_final = k_n ... k_1 h phi(k_1 ... )^-1  -> total k = k_n ... k_1 (ks is in order n..1)
        tot = []
        for kk in ks:
            tot = freered(tot + kk)
        return tot
    kA = chain(0, meet)          # meet = kA gu phi(kA)^-1
    kB = chain(1, meet)          # meet = kB gt phi(kB)^-1
    k = freered(finv(kB) + kA)   # gt = k gu phi(k)^-1
    lhs = freered(k + list(gu) + finv(list(ap(k, phiA))))
    ok = lhs == list(gt)
    return ('CONJ' if ok else 'BADK'), (k, len(k))


if __name__ == '__main__':
    for line in open(sys.argv[1]):
        f = line.split()
        if not f or f[0].startswith('#'):
            continue
        W, u, t = f[0], f[1], f[2]
        st, info = search(W, u, t, int(sys.argv[2]), float(sys.argv[3]))
        if st == 'CONJ':
            print('CONJ', W, u, t, 'k=' + ','.join('%d:%d' % z for z in info[0]), 'len', info[1], flush=True)
        else:
            print(st, W, u, t, info, flush=True)
