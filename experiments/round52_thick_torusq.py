#!/usr/bin/env python3
"""round52_thick_torusq.py -- Round 52, track thick.  Written for this round.

PSL(2,q) images for large q of presentations <x, y, z | r1, r2, r3> that reduce (one generator occurring once in a
relator is eliminated) to <a, b | s, s'> where s is cyclically a TORUS RELATION a^p b^r (p, r != 0).  In an
irreducible representation rho into SL(2, F_q), rho(a)^p = rho(b)^(-r) commutes with rho(a) and rho(b), hence is
scalar, so rho(a)^p = +-I and rho(b)^r = +-I: tr a and tr b take only the few values X with
[[X, 1], [-1, 0]]^p = +-I.  For each such pair (X, Y) all Z = tr ab in F_q are tested at once (numpy, vectorised over
Z) in the normal form A = [[X, 1], [-1, 0]], B = [[Y - u, 1], [(Y - u)u - 1, u]], u^2 + (X - Y)u + Z + 2 - XY = 0
(and the same with b replaced by b^-1 when the discriminant is a non-square), requiring rho(s) = +-I, rho(s') = +-I
and X^2 + Y^2 + Z^2 - XYZ - 4 != 0 (irreducible, so the image in PSL(2,q) is non-trivial).  The output is a
permutation certificate on the q + 1 points of the projective line (right action [s:t] -> [s:t] M), in the format
of experiments/round48_thick_permcheck.py, for the ORIGINAL generators x, y, z.

This is a search, not a proof of anything by itself: every certificate is re-checked by round48_thick_permcheck.py.
Usage: python3 -I -B round52_thick_torusq.py QMIN QMAX [--time SEC] < KEYS.tsv > OUT.txt
       (output lines: key<TAB>QUOT PSL(2,q) IMG P_x ; P_y ; P_z   or   key<TAB>NONE <reason>)
"""
import sys
import time
import numpy as np


def inv(w):
    return w[::-1].swapcase()


def red(w):
    st = []
    for c in w:
        if st and st[-1] == c.swapcase():
            st.pop()
        else:
            st.append(c)
    return ''.join(st)


def cyc(w):
    w = red(w)
    i, j = 0, len(w)
    while j - i >= 2 and w[i] == w[j - 1].swapcase():
        i += 1
        j -= 1
    return w[i:j]


def subst(w, g, s):
    si = inv(s)
    return red(''.join(s if c == g else (si if c == g.upper() else c) for c in w))


def reductions(key):
    """all (g, word for g, two remaining relators) with g occurring once in some relator"""
    rels = key.split(',')
    out = []
    for i, r in enumerate(rels):
        for g in 'xyz':
            if r.count(g) + r.count(g.upper()) == 1:
                p = r.find(g) if g in r else r.find(g.upper())
                rot = r[p:] + r[:p]
                e = 1 if rot[0] == g else -1
                s = inv(rot[1:]) if e == 1 else rot[1:]
                others = [cyc(subst(q, g, s)) for j, q in enumerate(rels) if j != i]
                out.append((g, s, others))
    return out


def torus_shape(w, a, b):
    """(p, r) if w is cyclically a^p b^r (both non-zero), else None"""
    w = cyc(w)
    if not w:
        return None
    # rotate so that w starts at a block boundary
    k = 0
    while k < len(w) and w[k].lower() == w[-1].lower():
        k += 1
        if k == len(w):
            return None
    w = w[k:] + w[:k]
    blocks = []
    for c in w:
        if blocks and blocks[-1][0] == c:
            blocks[-1][1] += 1
        else:
            blocks.append([c, 1])
    if len(blocks) != 2:
        return None
    ex = {}
    for c, n in blocks:
        ex[c.lower()] = n if c.islower() else -n
    if set(ex) != {a, b}:
        return None
    return ex[a], ex[b]


def mpow_pm_I(X, p, q):
    """is [[X,1],[-1,0]]^p = +-I mod q ?"""
    M = (1, 0, 0, 1)
    B = (X % q, 1, q - 1, 0)
    e = abs(p)
    while e:
        if e & 1:
            M = ((M[0] * B[0] + M[1] * B[2]) % q, (M[0] * B[1] + M[1] * B[3]) % q,
                 (M[2] * B[0] + M[3] * B[2]) % q, (M[2] * B[1] + M[3] * B[3]) % q)
        B = ((B[0] * B[0] + B[1] * B[2]) % q, (B[0] * B[1] + B[1] * B[3]) % q,
             (B[2] * B[0] + B[3] * B[2]) % q, (B[2] * B[1] + B[3] * B[3]) % q)
        e >>= 1
    return M[1] == 0 and M[2] == 0 and M[0] == M[3] and M[0] in (1, q - 1)


def primes(lo, hi):
    s = np.ones(hi + 1, dtype=bool)
    s[:2] = False
    for i in range(2, int(hi ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return [int(p) for p in np.nonzero(s)[0] if p >= max(lo, 5)]


def eval_word(word, mats, q):
    """mats: letter -> (a, b, c, d) arrays/scalars; returns the product (right to left order as written)"""
    n = None
    for v in mats.values():
        for t in v:
            if isinstance(t, np.ndarray):
                n = len(t)
    one = np.ones(n, dtype=np.int64)
    M = [one.copy(), 0 * one, 0 * one, one.copy()]
    for c in word:
        L = mats[c]
        M = [(M[0] * L[0] + M[1] * L[2]) % q, (M[0] * L[1] + M[1] * L[3]) % q,
             (M[2] * L[0] + M[3] * L[2]) % q, (M[2] * L[1] + M[3] * L[3]) % q]
    return M


def is_pm_I(M, q):
    return (M[1] == 0) & (M[2] == 0) & (M[0] == M[3]) & ((M[0] == 1) | (M[0] == q - 1))


def search_q(a, b, s, s2, p, r, q):
    """returns (X, Y, Z, u, flipped) or None"""
    Xs = [X for X in range(q) if mpow_pm_I(X, p, q) and X not in (2, q - 2)]
    Ys = [Y for Y in range(q) if mpow_pm_I(Y, r, q) and Y not in (2, q - 2)]
    if not Xs or not Ys:
        return None
    root = -np.ones(q, dtype=np.int64)
    for i in range(q):
        root[(i * i) % q] = i
    inv2 = pow(2, q - 2, q)
    Zall = np.arange(q, dtype=np.int64)
    for X in Xs:
        for Y in Ys:
            for flip in (False, True):
                # flip: search (a, b^-1): traces X, Y, Z' = XY - Z
                D = ((X - Y) ** 2 - 4 * (Zall + 2 - X * Y)) % q
                rt = root[D]
                ok = rt >= 0
                if not ok.any():
                    continue
                Z = Zall[ok]
                u = ((-(X - Y) + rt[ok]) * inv2) % q
                Bm = ((Y - u) % q, np.ones_like(u), ((Y - u) * u - 1) % q, u)
                Bi = (Bm[3], (-Bm[1]) % q, (-Bm[2]) % q, Bm[0])
                Am = (np.full_like(u, X % q), np.ones_like(u), np.full_like(u, q - 1), np.zeros_like(u))
                Ai = (np.zeros_like(u), np.full_like(u, q - 1), np.ones_like(u), np.full_like(u, X % q))
                if not flip:
                    mats = {a: Am, a.upper(): Ai, b: Bm, b.upper(): Bi}
                else:
                    mats = {a: Am, a.upper(): Ai, b: Bi, b.upper(): Bm}
                good = is_pm_I(eval_word(s, mats, q), q) & is_pm_I(eval_word(s2, mats, q), q)
                Ztrue = Z if not flip else (X * Y - Z) % q
                kap = (X * X + Y * Y + Ztrue * Ztrue - X * Y * Ztrue - 4) % q
                good &= kap != 0
                if good.any():
                    i = int(np.nonzero(good)[0][0])
                    return X, Y, int(Ztrue[i]), int(u[i]), flip
        # (the outer loops continue)
    return None


def mat_scalar(word, mats, q):
    M = (1, 0, 0, 1)
    for c in word:
        L = mats[c]
        M = ((M[0] * L[0] + M[1] * L[2]) % q, (M[0] * L[1] + M[1] * L[3]) % q,
             (M[2] * L[0] + M[3] * L[2]) % q, (M[2] * L[1] + M[3] * L[3]) % q)
    return M


def perm_cycles(M, q):
    """permutation of the q + 1 points [1:t] (t + 1) and [0:1] (q + 1) under p -> p M (row vector)"""
    def img(pt):
        s_, t_ = pt
        u_, v_ = (s_ * M[0] + t_ * M[2]) % q, (s_ * M[1] + t_ * M[3]) % q
        if u_ != 0:
            return (1, v_ * pow(u_, q - 2, q) % q)
        return (0, 1)
    def num(pt):
        return pt[1] + 1 if pt[0] == 1 else q + 1
    pts = [(1, t) for t in range(q)] + [(0, 1)]
    perm = {num(pt): num(img(pt)) for pt in pts}
    seen, cyc_ = set(), []
    for i in range(1, q + 2):
        if i in seen or perm[i] == i:
            seen.add(i)
            continue
        c = [i]
        seen.add(i)
        j = perm[i]
        while j != i:
            c.append(j)
            seen.add(j)
            j = perm[j]
        cyc_.append('(' + ','.join(map(str, c)) + ')')
    return ''.join(cyc_) if cyc_ else '()'


def main():
    qmin, qmax = int(sys.argv[1]), int(sys.argv[2])
    tlim = 1e9
    if '--time' in sys.argv:
        tlim = float(sys.argv[sys.argv.index('--time') + 1])
    plist = primes(qmin, qmax)
    for line in sys.stdin:
        if not line.strip() or line.startswith('#'):
            continue
        key = next(f for f in line.rstrip('\n').split('\t') if ',' in f)
        t0 = time.time()
        found = None
        tried = False
        for g, gw, (s1, s2) in reductions(key):
            a, b = [h for h in 'xyz' if h != g]
            for s, s_ in ((s1, s2), (s2, s1)):
                sh = torus_shape(s, a, b)
                if not sh:
                    continue
                tried = True
                p, r = sh
                for q in plist:
                    if time.time() - t0 > tlim:
                        break
                    res = search_q(a, b, s, s_, p, r, q)
                    if res:
                        found = (g, gw, a, b, q, res)
                        break
                if found:
                    break
            if found:
                break
        if not found:
            print('%s\tNONE %s' % (key, 'no torus relation' if not tried else 'q <= %d' % qmax))
            sys.stdout.flush()
            continue
        g, gw, a, b, q, (X, Y, Z, u, flip) = found
        A = (X % q, 1, q - 1, 0)
        Ai = (0, q - 1, 1, X % q)
        Bm = ((Y - u) % q, 1, ((Y - u) * u - 1) % q, u % q)
        Bi = (Bm[3], (-Bm[1]) % q, (-Bm[2]) % q, Bm[0])
        if flip:
            Bm, Bi = Bi, Bm
        mats = {a: A, a.upper(): Ai, b: Bm, b.upper(): Bi}
        G = mat_scalar(gw, mats, q)
        img = {a: A, b: Bm, g: G}
        print('%s\tQUOT PSL(2,%d) IMG %s' % (key, q, ' ; '.join(perm_cycles(img[h], q) for h in 'xyz')))
        sys.stdout.flush()


if __name__ == '__main__':
    main()
