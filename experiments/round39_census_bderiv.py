#!/usr/bin/env python3
"""Round 39, track census: an explicit derivation of b^10 = 1 in
    L = < a, b | a^2, u^5, v^2 >,  u = b^-1 a b a b a,  v = a B a B a b a B a B a b a B   (A = a^-1, B = b^-1).

Method (exact, integer words):
  1. L acts on the 12 points of the projective line over F_11 (L ->> PSL(2,11) acting on the cosets of the
     preimage H of a Borel subgroup 11:5; b fixes the point 1).  The permutations are hard-coded and checked
     against the three relators (they only guide the construction; correctness rests on step 5).
  2. Reidemeister-Schreier: Schreier transversal by BFS, Schreier generators s(c,x) = t_c x t_{c.x}^-1,
     rewritten relators t_c R t_c^-1 (one per coset and relator).
  3. Tietze moves with PROOF TRACKING.  Every relator Q of the current presentation of H carries a proof, a DAG
     whose expansion is a product prod_i g_i R_{r_i}^{e_i} g_i^-1 equal to value(Q) (value() substitutes the
     a,b-words of the Schreier generators).  Moves: (E) eliminate a generator occurring once in a relator,
     (S) replace a piece w of R_j by c^-1 when R_i = w c with |w| > |c|.  The generator s(1,b) = b is kept.
  4. In the final presentation two relators X, Y (up to rotation and inversion) satisfy X^-1 Y = s(1,b)^10.
  5. The proof of X^-1 Y is expanded and reduced: it equals b^10.
Modes:  --free  : work in the free group F(a,b); a^2 is relator 0 (certificate checked by free reduction).
        --gamma : work in Gamma = <a,b | a^2> = C2 * Z (a is an involution, relators u^5, v^2 only; the
                  certificate is checked by reduction in Gamma: aa -> 1, bB -> 1, Bb -> 1).
Output: an SLP certificate (straight-line program of proof nodes), checked here and independently by
experiments/round39_census_bcheck.py.

Usage: python3 -B experiments/round39_census_bderiv.py [--free|--gamma] [--order abB|bBa|...] OUT_CERT
"""
import sys
from collections import deque

MODE = 'free'
ORDER = 'abB'
args = [x for x in sys.argv[1:]]
if '--gamma' in args:
    MODE = 'gamma'
    args.remove('--gamma')
if '--free' in args:
    args.remove('--free')
if '--order' in args:
    i = args.index('--order')
    ORDER = args[i + 1]
    del args[i:i + 2]
OUT = args[0] if args else None


def red(w):
    """reduction in F(a,b) (free mode) or in Gamma = C2 * Z (gamma mode)"""
    out = []
    if MODE == 'free':
        for x in w:
            if out and out[-1] == -x:
                out.pop()
            else:
                out.append(x)
    else:
        for x in w:
            if x == -1:
                x = 1
            if out and ((x == 1 and out[-1] == 1) or (x != 1 and out[-1] == -x)):
                out.pop()
            else:
                out.append(x)
    return out


def inv(w):
    if MODE == 'free':
        return [-x for x in reversed(w)]
    return [1 if abs(x) == 1 else -x for x in reversed(w)]


def parse(s):
    m = {'a': 1, 'A': -1, 'b': 2, 'B': -2}
    return [m[c] for c in s]


def show(w):
    m = {1: 'a', -1: 'A', 2: 'b', -2: 'B'}
    return ''.join(m[x] for x in w) if w else '1'


U = parse('Bababa')
V = parse('aBaBabaBaBabaB')
RELS = [parse('aa'), U * 5, V * 2]
RUSED = [0, 1, 2] if MODE == 'free' else [1, 2]

# action of L on 12 points (GAP FactorCosetAction of an index-12 subgroup; lists i -> i^g, 1-based)
PA = [2, 1, 5, 7, 3, 9, 4, 11, 6, 12, 8, 10]
PB = [1, 3, 6, 2, 5, 8, 10, 4, 7, 11, 12, 9]
N = 12
perm = {1: [p - 1 for p in PA], 2: [p - 1 for p in PB]}
for g in (1, 2):
    p = perm[g]
    q = [0] * N
    for i in range(N):
        q[p[i]] = i
    perm[-g] = q


def act(c, w):
    for x in w:
        c = perm[x][c]
    return c


for r in RELS:
    assert all(act(c, r) == c for c in range(N)), "relator does not act trivially"
assert act(0, [2]) == 0, "b must fix the base point"
assert all(perm[1][perm[1][c]] == c for c in range(N))

# Schreier transversal by BFS
letters = parse(ORDER)
trans = {0: []}
dq = deque([0])
while dq:
    c = dq.popleft()
    for x in letters:
        d = perm[x][c]
        if d not in trans:
            trans[d] = trans[c] + [x]
            dq.append(d)
assert len(trans) == N

gid, gval = {}, {}
for c in range(N):
    for x in (1, 2):
        d = perm[x][c]
        if MODE == 'gamma' and x == 1 and d < c:
            continue                      # s(c,a) = s(c.a,a)^-1 in Gamma
        w = red(trans[c] + [x] + inv(trans[d]))
        if w:
            gid[(c, x)] = len(gid) + 1
            gval[gid[(c, x)]] = w
SB = gid[(0, 2)]
assert gval[SB] == [2]


def rewrite(c, w):
    out = []
    for x in w:
        if MODE == 'gamma' and abs(x) == 1:
            d = perm[1][c]
            if c < d:
                k = gid.get((c, 1))
                if k:
                    out.append(k)
            else:
                k = gid.get((d, 1))
                if k:
                    out.append(-k)
            c = d
        elif x > 0:
            k = gid.get((c, x))
            if k:
                out.append(k)
            c = perm[x][c]
        else:
            c2 = perm[x][c]
            k = gid.get((c2, -x))
            if k:
                out.append(-k)
            c = c2
    return out, c


def val(word):
    out = []
    for k in word:
        out.extend(gval[k] if k > 0 else inv(gval[-k]))
    return red(out)


def gfr(w):
    """free reduction of words in the Schreier generators"""
    out = []
    for x in w:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    return out


# ---- proofs: DAG nodes  ('leaf', g, r, e) | ('conj', h, n) | ('inv', n) | ('cat', (n1, ..., nk))
_size = {}


def psize(n):
    if id(n) in _size:
        return _size[id(n)][1]
    stack = [n]
    while stack:
        m = stack[-1]
        if id(m) in _size:
            stack.pop()
            continue
        kind = m[0]
        if kind == 'leaf':
            _size[id(m)] = (m, 1)
            stack.pop()
        elif kind in ('conj', 'inv'):
            ch = m[2] if kind == 'conj' else m[1]
            if id(ch) in _size:
                _size[id(m)] = (m, _size[id(ch)][1])
                stack.pop()
            else:
                stack.append(ch)
        else:
            todo = [c for c in m[1] if id(c) not in _size]
            if todo:
                stack.extend(todo)
            else:
                _size[id(m)] = (m, sum(_size[id(c)][1] for c in m[1]))
                stack.pop()
    return _size[id(n)][1]


def factors(n):
    out = []
    stack = [(n, (), False)]
    while stack:
        m, h, iv = stack.pop()
        kind = m[0]
        if kind == 'leaf':
            out.append((tuple(red(list(h) + list(m[1]))), m[2], -m[3] if iv else m[3]))
        elif kind == 'conj':
            stack.append((m[2], tuple(red(list(h) + list(m[1]))), iv))
        elif kind == 'inv':
            stack.append((m[1], h, not iv))
        else:
            ch = m[1] if iv else tuple(reversed(m[1]))
            for c in ch:
                stack.append((c, h, iv))
    return out


def expand_factors(fs):
    """streaming reduction of prod g R^e g^-1"""
    out = []
    gam = MODE == 'gamma'
    for g, r, e in fs:
        for x in list(g) + (RELS[r] if e > 0 else inv(RELS[r])) + inv(list(g)):
            if gam and x == -1:
                x = 1
            if out and (out[-1] == -x or (gam and x == 1 and out[-1] == 1)):
                out.pop()
            else:
                out.append(x)
    return out


def pinv(p):
    return ('inv', p)


def pconj(h, p):
    return ('conj', tuple(h), p)


def pcat(*ns):
    return ('cat', tuple(ns))


def cyc(rel):
    word, proof = rel
    word = gfr(word)
    while len(word) >= 2 and word[0] == -word[-1]:
        proof = pconj(inv(val([word[0]])), proof)
        word = word[1:-1]
    return (word, proof)


def rotate(rel, i):
    word, proof = rel
    p = word[:i]
    return (word[i:] + p, pconj(inv(val(p)), proof))


def inv_g(w):
    return [-x for x in reversed(w)]


def rinv(rel):
    return (inv_g(rel[0]), pinv(rel[1]))


def eliminate(rels, gens):
    best = None
    for i, (w, p) in enumerate(rels):
        for s in set(abs(x) for x in w):
            if s == SB:
                continue
            if sum(1 for x in w if abs(x) == s) == 1:
                key = (len(w), psize(p))
                if best is None or key < best[0]:
                    best = (key, i, s)
    if best is None:
        return None
    _, i, s = best
    r0 = rels[i]
    rest = rels[:i] + rels[i + 1:]
    j = next(t for t, x in enumerate(r0[0]) if abs(x) == s)
    r0 = rotate(r0, j)
    if r0[0][0] == -s:
        r0 = rinv(r0)
        r0 = rotate(r0, len(r0[0]) - 1)
    assert r0[0][0] == s
    W = r0[0][1:]                            # s = W^-1 in H
    Winv = inv_g(W)
    newrels = []
    for (w, p) in rest:
        if all(abs(x) != s for x in w):
            newrels.append((w, p))
            continue
        neww, ins, pre = [], [], []
        for x in w:
            if x == s:
                ins.append(pconj(val(pre), pinv(r0[1])))
                neww.extend(Winv)
            elif x == -s:
                ins.append(pconj(val(pre + [x]), r0[1]))
                neww.extend(W)
            else:
                neww.append(x)
            pre.append(x)
        rel = cyc((gfr(neww), pcat(*ins, p)))
        if rel[0]:
            newrels.append(rel)
    gens.discard(s)
    return newrels


def shorten(rels):
    best = None
    for i, Ri in enumerate(rels):
        n = len(Ri[0])
        for orient in (0, 1):
            wi = Ri[0] if orient == 0 else inv_g(Ri[0])
            for k in range(n):
                rot = wi[k:] + wi[:k]
                for l in range(n - 1, n // 2, -1):
                    gain = 2 * l - n
                    if best is not None and gain < best[0][0]:
                        break
                    w = rot[:l]
                    for j, Rj in enumerate(rels):
                        if j == i or len(Rj[0]) < l:
                            continue
                        m = len(Rj[0])
                        ext = Rj[0] + Rj[0][:l - 1]
                        for p in range(m):
                            if ext[p:p + l] == w:
                                key = (gain, -psize(Ri[1]))
                                if best is None or key > best[0]:
                                    best = (key, i, orient, k, l, j, p)
                                break
    if best is None:
        return None
    _, i, orient, k, l, j, p = best
    Ri = rels[i] if orient == 0 else rinv(rels[i])
    roti = rotate(Ri, k)                     # = w c
    c = roti[0][l:]
    Rj = rotate(rels[j], p)                  # = w rest
    neww = inv_g(c) + Rj[0][l:]
    rel = cyc((gfr(neww), pcat(pinv(roti[1]), Rj[1])))
    out = [r for t, r in enumerate(rels) if t != j]
    if rel[0]:
        out.append(rel)
    return out


def dedup(rels):
    seen, out = set(), []
    for (w, p) in sorted(rels, key=lambda r: (len(r[0]), psize(r[1]))):
        keys = []
        for ww in (w, inv_g(w)):
            for k in range(len(ww)):
                keys.append(tuple(ww[k:] + ww[:k]))
        key = min(keys)
        if key not in seen:
            seen.add(key)
            out.append((w, p))
    return out


def write_slp(root, path, target):
    ids = {}
    lines = []
    stack = [root]
    while stack:
        m = stack[-1]
        if id(m) in ids:
            stack.pop()
            continue
        kind = m[0]
        chs = [m[2]] if kind == 'conj' else ([m[1]] if kind == 'inv' else (list(m[1]) if kind == 'cat' else []))
        todo = [c for c in chs if id(c) not in ids]
        if todo:
            stack.extend(todo)
            continue
        stack.pop()
        k = len(ids)
        ids[id(m)] = k
        if kind == 'leaf':
            lines.append(f"{k} L {show(list(m[1]))} {m[2]} {m[3]}")
        elif kind == 'conj':
            lines.append(f"{k} C {show(list(m[1]))} {ids[id(m[2])]}")
        elif kind == 'inv':
            lines.append(f"{k} I {ids[id(m[1])]}")
        else:
            lines.append(f"{k} T " + ' '.join(str(ids[id(c)]) for c in m[1]))
    with open(path, 'w') as f:
        f.write("# Round 39 census: SLP certificate for b^10 = prod_i g_i R_{r_i}^{e_i} g_i^-1\n")
        f.write("# L = <a,b | R0, R1, R2>, R0 = aa, R1 = (Bababa)^5, R2 = (aBaBabaBaBabaB)^2  (A = a^-1, B = b^-1)\n")
        f.write("# node lines: 'k L g r e' = g R_r^e g^-1 ; 'k C h j' = h P_j h^-1 ; 'k I j' = P_j^-1 ;\n")
        f.write("#             'k T j1 j2 ...' = P_j1 P_j2 ... ; words in a,A,b,B ('1' = empty)\n")
        f.write(f"# MODE {MODE}: reduction in " + ("the free group F(a,b)" if MODE == 'free' else
                                                 "Gamma = <a,b | a^2> (aa -> 1)") + "\n")
        f.write("# checker: python3 -B experiments/round39_census_bcheck.py THIS_FILE\n")
        f.write(f"MODE {MODE}\n")
        f.write(f"TARGET {show(target)}\n")
        for ln in lines:
            f.write(ln + "\n")
        f.write(f"ROOT {ids[id(root)]}\n")
    return len(lines)


def main():
    rels = []
    for c in range(N):
        for r in RUSED:
            w, c2 = rewrite(c, RELS[r])
            assert c2 == c
            rel = cyc((w, ('leaf', tuple(trans[c]), r, 1)))
            if rel[0]:
                rels.append(rel)
    gens = set(gval)
    print(f"mode {MODE}, transversal order {ORDER}: index {N}, {len(gens)} Schreier generators, "
          f"{len(rels)} non-trivial rewritten relators")
    step = 0
    while True:
        rels = dedup(rels)
        r = eliminate(rels, gens)
        if r is None:
            r = shorten(rels)
        if r is None:
            break
        rels = r
        step += 1
    print(f"Tietze moves: {step}; generators {sorted(gens)} (s(1,b) = S{SB}), {len(rels)} relators")
    for (w, p) in rels:
        print("   ", ' '.join(('' if x > 0 else '-') + 'S' + str(abs(x)) for x in w), f"  [proof size {psize(p)}]")
    for k in sorted(gens):
        print(f"    S{k} = {show(gval[k])}")
    target = [SB] * 10
    cands = []
    for rel in rels:
        if len(rel[0]) > 40:
            continue
        for rr in (rel, rinv(rel)):
            for i in range(len(rr[0])):
                cands.append(rotate(rr, i))
    best = None
    for X in cands:
        for Y in cands:
            z = gfr(inv_g(X[0]) + Y[0])
            if z == target or z == [-SB] * 10:
                pr = pcat(pinv(X[1]), Y[1])
                if z != target:
                    pr = pinv(pr)
                if best is None or psize(pr) < psize(best):
                    best = pr
    assert best is not None, "no pair X, Y with X^-1 Y = b^(+-10)"
    print("expanded size of the derivation:", psize(best))
    fs = factors(best)
    cert = []
    for g, r, e in fs:
        if cert and cert[-1][0] == g and cert[-1][1] == r and cert[-1][2] == -e:
            cert.pop()
        else:
            cert.append((g, r, e))
    cnt = [sum(1 for c in cert if c[1] == r) for r in range(3)]
    tot = sum(2 * len(g) + len(RELS[r]) for g, r, e in cert)
    print(f"expanded certificate after adjacent cancellation: {len(cert)} factors "
          f"(a^2: {cnt[0]}, u^5: {cnt[1]}, v^2: {cnt[2]}), total length {tot}, "
          f"max conjugator length {max(len(g) for g, r, e in cert)}")
    ok = expand_factors(cert) == [2] * 10
    print("reduction of the product equals b^10:", ok)
    assert ok
    if OUT:
        n = write_slp(best, OUT, [2] * 10)
        print(f"SLP certificate with {n} nodes written to {OUT}")


if __name__ == '__main__':
    main()
