#!/usr/bin/env python3
"""Round 46 (track thick): independent checks of the genus-3 thickenability tester (round46_thick_g3.cpp).

(a) BRUTE FORCE (exponential, small inputs).  For a multiword over x, y, z (capitals inverse) every occurrence of a
    letter gives an in-dart at the hole of that letter and an out-dart at the hole of its inverse; every cyclic corner
    joins the out-dart of one occurrence to the in-dart of the next (an edge of the Whitehead graph).  An admissible
    rotation system chooses a cyclic order at hole g and puts at hole G the reversed image under eta (eta pairs the
    two darts of one occurrence).  The multiword is geometric iff some admissible rotation system is planar
    (V - E + F = 2 C).  No skeletons, bands or twists are used: this is a different algorithm from the tester.
(b) FORWARD GENERATOR of positive controls: random planar rotation systems of random loopless multigraphs on the six
    holes, random band weights with d_g = d_G, random twists; the arcs and handle gluings p -> t - p are traced into
    closed curves.  Every multiword produced this way is geometric by construction.

Usage:
  python3 -I -B round46_thick_g3brute.py brute < lines         ("w1 w2 [w3]" per line) -> GEOMETRIC / NOT_GEOMETRIC
  python3 -I -B round46_thick_g3brute.py forward N SEED MAXL NCURVES > lines
"""
import itertools
import random
import sys

LET = 'xXyYzZ'
IDX = {c: i for i, c in enumerate(LET)}


def inv(l):
    return l ^ 1


def brute(words):
    ws = [[IDX[c] for c in w] for w in words]
    # darts: (occ, kind) kind 0 = in-dart at hole w[i], 1 = out-dart at hole inv(w[i])
    occ = []
    for wi, w in enumerate(ws):
        for i, l in enumerate(w):
            occ.append((wi, i, l))
    n = len(occ)
    pos = {}
    k = 0
    for wi, w in enumerate(ws):
        for i in range(len(w)):
            pos[(wi, i)] = k
            k += 1
    hole_darts = {h: [] for h in range(6)}
    for o, (wi, i, l) in enumerate(occ):
        hole_darts[l].append(2 * o)          # in-dart
        hole_darts[inv(l)].append(2 * o + 1)  # out-dart
    # edge partner alpha: out-dart of occurrence (wi, i) <-> in-dart of occurrence (wi, i+1)
    alpha = {}
    for wi, w in enumerate(ws):
        m = len(w)
        for i in range(m):
            a = 2 * pos[(wi, i)] + 1
            b = 2 * pos[(wi, (i + 1) % m)]
            alpha[a] = b
            alpha[b] = a
    eta = {}
    for o in range(n):
        eta[2 * o] = 2 * o + 1
        eta[2 * o + 1] = 2 * o
    V = sum(1 for h in range(6) if hole_darts[h])
    E = n
    # components of the Whitehead graph
    par = list(range(6))

    def f(a):
        while par[a] != a:
            a = par[a]
        return a
    for o, (wi, i, l) in enumerate(occ):
        nxt = ws[wi][(i + 1) % len(ws[wi])]
        par[f(inv(l))] = f(nxt)
    C = len({f(h) for h in range(6) if hole_darts[h]})
    gens = [g for g in range(3) if hole_darts[2 * g]]
    choices = []
    for g in gens:
        ds = hole_darts[2 * g]
        first, rest = ds[0], ds[1:]
        choices.append([[first] + list(p) for p in itertools.permutations(rest)])
    for combo in itertools.product(*choices):
        sigma = {}
        for g, order in zip(gens, combo):
            d = len(order)
            for j in range(d):
                sigma[order[j]] = order[(j + 1) % d]
            rev = [eta[order[d - 1 - j]] for j in range(d)]
            for j in range(d):
                sigma[rev[j]] = rev[(j + 1) % d]
        seen = set()
        F = 0
        for d0 in sigma:
            if d0 in seen:
                continue
            F += 1
            a = d0
            while a not in seen:
                seen.add(a)
                a = sigma[alpha[a]]
        if V - E + F == 2 * C:
            return True
    return False


def forward(N, seed, maxl, ncurves):
    rnd = random.Random(seed)
    out = set()
    tries = 0
    while len(out) < N and tries < 2000000:
        tries += 1
        E = rnd.randint(3, 9)
        ep = []
        for _ in range(E):
            a, b = rnd.sample(range(6), 2)
            ep.append((a, b))
        ends = {h: [] for h in range(6)}
        for e, (a, b) in enumerate(ep):
            ends[a].append(2 * e)
            ends[b].append(2 * e + 1)
        if any(len(ends[2 * g]) == 0 and len(ends[2 * g + 1]) == 0 for g in range(3)):
            pass
        rot = {}
        for h in range(6):
            r = ends[h][:]
            rnd.shuffle(r)
            rot[h] = r
        sigma = {}
        for h in range(6):
            r = rot[h]
            for j in range(len(r)):
                sigma[r[j]] = r[(j + 1) % len(r)]
        par = list(range(6))

        def f(a):
            while par[a] != a:
                a = par[a]
            return a
        for (a, b) in ep:
            par[f(a)] = f(b)
        Vs = [h for h in range(6) if ends[h]]
        C = len({f(h) for h in Vs})
        seen = set()
        F = 0
        for d0 in sigma:
            if d0 in seen:
                continue
            F += 1
            a = d0
            while a not in seen:
                seen.add(a)
                a = sigma[a ^ 1]
        if len(Vs) - E + F != 2 * C:
            continue
        wt = [rnd.randint(1, 3) for _ in range(E)]
        d = [0] * 6
        for e, (a, b) in enumerate(ep):
            d[a] += wt[e]
            d[b] += wt[e]
        if any(d[2 * g] != d[2 * g + 1] for g in range(3)) or sum(d) // 2 > maxl:
            continue
        # positions
        start = {}
        for h in range(6):
            p = 0
            for de in rot[h]:
                start[de] = p
                p += wt[de >> 1]
        arc = {}
        for e, (a, b) in enumerate(ep):
            for j in range(wt[e]):
                pu = start[2 * e] + j
                pv = start[2 * e + 1] + wt[e] - 1 - j
                arc[(a, pu)] = (b, pv)
                arc[(b, pv)] = (a, pu)
        tw = [rnd.randrange(d[2 * g]) if d[2 * g] else 0 for g in range(3)]
        vis = set()
        curves = []
        for h in range(6):
            for p in range(d[h]):
                if (h, p) in vis:
                    continue
                cw = []
                ch, cp = h, p
                while (ch, cp) not in vis:
                    vis.add((ch, cp))
                    cw.append(LET[ch])
                    g = ch >> 1
                    q = (tw[g] - cp) % d[ch]
                    ch, cp = arc[(ch ^ 1, q)]
                curves.append(''.join(cw))
        # each curve appears twice (both orientations); keep one orientation each
        canon = {}
        for c in curves:
            invc = ''.join(LET[IDX[x] ^ 1] for x in reversed(c))
            key = min(min(c[i:] + c[:i] for i in range(len(c))), min(invc[i:] + invc[:i] for i in range(len(invc))))
            canon.setdefault(key, c)
        if len(curves) != 2 * len(canon) or len(canon) != ncurves:
            continue
        out.add(' '.join(sorted(canon.values())))
    for l in sorted(out):
        print(l)


def main():
    if sys.argv[1] == 'brute':
        for line in sys.stdin:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            ws = line.replace(',', ' ').split()
            print(('GEOMETRIC' if brute(ws) else 'NOT_GEOMETRIC'), line)
            sys.stdout.flush()
    elif sys.argv[1] == 'forward':
        forward(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]))


if __name__ == '__main__':
    main()
