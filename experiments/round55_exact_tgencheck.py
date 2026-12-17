#!/usr/bin/env python3
"""Round 55, track exact: a randomized completeness check of round55_exact_tgen against R49's `tile test` (research/round-55-exact.md
section 2.2).  For one pair (W, u) and the TILE line of the generator (the set Tile_3(u; L)), build words near the generated ones
(single-letter substitutions, insertions/deletions of a cancelling-free letter, rotations of glued halves), keep those that are
cyclically reduced, Dehn-reduced, of length <= L with phi(v) = +-phi(u), and write them as one CERT3 line for `tile test`.  Every
word that `tile test` KEEPs must then lie in the generated set (the converse is checked on the generated words themselves).
usage: round55_exact_tgencheck.py make TILEFILE W N SEED OUT      (OUT: CERT3 lines, mutants and the generated words)
       round55_exact_tgencheck.py compare TILEFILE W TESTOUT
"""
import sys, random

INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def inv(w): return ''.join(INV[c] for c in reversed(w))


def canon(w):
    best = w
    for z in (w, inv(w)):
        for i in range(len(z)):
            a = z[i:] + z[:i]
            if a < best: best = a
    return best


def rels(W):
    R = set()
    for z in (W, inv(W)):
        for i in range(len(z)): R.add(z[i:] + z[:i])
    return R


def dehn_ok(v, R, n):
    N = len(v); vv = v * 3
    pref = set()
    for r in R:
        for l in range(1, n + 1): pref.add(r[:l])
    for p in range(N):
        k = 0
        while k < min(N, n) and vv[p:p + k + 1] in pref: k += 1
        if 2 * k > n: return False
    return True


def cycred(v):
    if not v: return False
    for i in range(len(v)):
        if v[i] == INV[v[(i + 1) % len(v)]]: return False
    return True


def phi(W, w):
    ex = sum(1 if c == 'x' else -1 if c == 'X' else 0 for c in W); ey = sum(1 if c == 'y' else -1 if c == 'Y' else 0 for c in W)
    px, py = ey, -ex
    return sum(px if c == 'x' else -px if c == 'X' else py if c == 'y' else -py for c in w)


def tile_words(fn, W):
    for ln in open(fn):
        f = ln.split()
        if f and f[0] == 'TILE' and f[2] == W: return f[f.index('u') + 1], int(f[f.index('L') + 1]), f[f.index('words') + 2:]
    raise SystemExit('no TILE line')


def main():
    if sys.argv[1] == 'make':
        fn, W, N, seed, out = sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
        u, L, ws = tile_words(fn, W); R = rels(W); n = len(W); rnd = random.Random(seed); pu = phi(W, u)
        S = set(ws); muts = set(); tries = 0
        while len(muts) < N and tries < 200 * N:
            tries += 1; w = rnd.choice(ws); k = rnd.randrange(3)
            if k == 0:
                i = rnd.randrange(len(w)); w = w[:i] + rnd.choice('xXyY') + w[i + 1:]
            elif k == 1:
                i = rnd.randrange(len(w)); j = rnd.randrange(len(w)); w = w[:i] + rnd.choice('xXyY') + w[i:]; w = w[:j] + w[j + 1:]
            else:
                z = rnd.choice(ws); i = rnd.randrange(1, len(w)); j = rnd.randrange(1, len(z)); w = w[:i] + z[j:]
            if len(w) > L or len(w) < 2 or not cycred(w) or abs(phi(W, w)) != abs(pu) or not dehn_ok(w, R, n): continue
            c = canon(w)
            if c in S or c == canon(u): continue
            muts.add(c)
        with open(out, 'w') as o:
            o.write('CERT3 W %s s %s L %d u %s %s\n' % (W, u, L, u, ' '.join('NEW3:' + m for m in sorted(muts))))
            o.write('CERT3 W %s s %s L %d u %s %s\n' % (W, u, L, u, ' '.join('NEW3:' + m for m in ws)))
        print('mutants', len(muts), 'tries', tries, 'generated', len(ws))
    else:
        fn, W, tout = sys.argv[2], sys.argv[3], sys.argv[4]
        u, L, ws = tile_words(fn, W); S = set(ws)
        keep_out = keep_in = drop_in = 0; bad = []
        for ln in open(tout):
            f = ln.split()
            if len(f) >= 7 and f[0] in ('KEEP', 'DROP', 'HANG', 'LIMIT'):
                v = f[6]
                if v in S:
                    if f[0] == 'KEEP': keep_in += 1
                    else: drop_in += 1; bad.append(ln.strip())
                elif f[0] != 'DROP': keep_out += 1; bad.append(ln.strip())
        print('generated words: KEEP %d, not KEEP %d;  mutants not generated: KEEP/HANG/LIMIT %d (must be 0)' % (keep_in, drop_in, keep_out))
        for b in bad[:10]: print('BAD', b)


if __name__ == '__main__':
    main()
