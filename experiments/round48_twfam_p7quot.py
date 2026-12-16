#!/usr/bin/env python3
"""Round 48 twfam: finite-quotient test for torus partners of the members (research/round-48-twfam.md, section 3.3).

If a word w has a T(2,P)-partner, some psi in Aut F2 has psi(w) ~ c^{+-1} in G_P = <x, y | x^P y^2> (c = R38's c1 for
P = 5, c0 for P = 7; R38's key test also allows iota(psi(w)), which is the same condition for iota psi).  Then for every
homomorphism pi: Z/P * Z/2 -> S_d (x -> a, y -> b) the pair (pi rho psi(x), pi rho psi(y)) lies in the orbit of
(a, b) under Nielsen moves (Aut F2 acting on Hom(F2, S_d) by precomposition) and w evaluated at it is conjugate to
pi(rho(c))^{+-1}, so it has the cycle type of pi(rho(c)).  Hence: if NO pair of the orbit gives w that cycle type, w has
NO T(2,P)-partner at all (an obstruction, checkable from the printed permutations).  The orbit is enumerated exactly
(breadth first, pairs up to simultaneous conjugation in S_d by a canonical relabelling; the moves (g,h) -> (h,g),
(g^-1,h), (gh,h) generate Aut F2).
Sanity: for P = 5 the members DO have partners, so the target cycle type must be found in every action.
usage: python3 round48_twfam_p7quot.py P NREPS SEED MAXSTATES [DEGREES]   (DEGREES like 7-15)
"""
import sys, os, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round38_twinf_partners import c0, c1
from round36_peak_wh import cred
from round46_twfam_orbitdrv import word


def compose(p, q):                      # first p, then q (right action, words read left to right)
    return tuple(q[i] for i in p)


def inverse(p):
    r = [0] * len(p)
    for i, j in enumerate(p):
        r[j] = i
    return tuple(r)


def evalw(w, g, h):
    m = {'x': g, 'X': inverse(g), 'y': h, 'Y': inverse(h)}
    cur = list(range(len(g)))
    for c in w:
        p = m[c]
        cur = [p[i] for i in cur]
    return tuple(cur)


def ctype(p):
    seen, out = [False] * len(p), []
    for i in range(len(p)):
        if not seen[i]:
            n, j = 0, i
            while not seen[j]:
                seen[j] = True
                j = p[j]
                n += 1
            out.append(n)
    return tuple(sorted(out))


def canon(g, h):
    d, best = len(g), None
    for s in range(d):
        lab, order, k = [-1] * d, [s], 0
        lab[s] = 0
        while k < len(order):
            v = order[k]
            k += 1
            for p in (g, h):
                u = p[v]
                if lab[u] < 0:
                    lab[u] = len(order)
                    order.append(u)
        if len(order) < d:
            return None
        key = (tuple(lab[g[order[i]]] for i in range(d)), tuple(lab[h[order[i]]] for i in range(d)))
        if best is None or key < best:
            best = key
    return best


def random_rep(rng, P, d):
    q = rng.randint(1, d // P)
    t = rng.randint(1, d // 2)
    pts = list(range(d))
    rng.shuffle(pts)
    a = list(range(d))
    for c in range(q):
        cyc = pts[c * P:(c + 1) * P]
        for r in range(P):
            a[cyc[r]] = cyc[(r + 1) % P]
    rng.shuffle(pts)
    b = list(range(d))
    for c in range(t):
        b[pts[2 * c]], b[pts[2 * c + 1]] = pts[2 * c + 1], pts[2 * c]
    return tuple(a), tuple(b)


def orbit(a, b, maxstates):
    st = canon(a, b)
    if st is None:
        return None
    seen, fr = {st}, [st]
    while fr:
        nf = []
        for g, h in fr:
            for g2, h2 in ((h, g), (inverse(g), h), (compose(g, h), h)):
                c = canon(g2, h2)
                if c not in seen:
                    seen.add(c)
                    nf.append(c)
                    if len(seen) > maxstates:
                        return 'big'
        fr = nf
    return seen


def main():
    P, nreps, seed, maxst = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    dlo, dhi = (int(v) for v in (sys.argv[5] if len(sys.argv) > 5 else '7-15').split('-'))
    c = {5: c1, 7: c0}[P]
    ws = {t: cred(word(t)) for t in ('m344', 'm504')}
    rng = random.Random(seed)
    tried = done = 0
    obstr = {t: 0 for t in ws}
    while done < nreps and tried < 50 * nreps:
        tried += 1
        d = rng.randint(dlo, dhi)
        a, b = random_rep(rng, P, d)
        orb = orbit(a, b, maxst)
        if orb is None or orb == 'big':
            continue
        done += 1
        target = ctype(evalw(c, a, b))
        line = f"P={P} d={d} a={','.join(map(str, a))} b={','.join(map(str, b))} orbit {len(orb)} target {target}:"
        for t, w in ws.items():
            cts = {}
            for g, h in orb:
                ct = ctype(evalw(w, g, h))
                cts[ct] = cts.get(ct, 0) + 1
            hit = cts.get(target, 0)
            if hit == 0:
                obstr[t] += 1
            line += f" {t} {'found ' + str(hit) if hit else 'OBSTRUCTION'} ({len(cts)} cycle types)"
        print(line, flush=True)
    print(f"# P={P}: {done} actions with Nielsen orbit <= {maxst} pairs (tried {tried}); obstructions: {obstr}")


if __name__ == '__main__':
    main()
