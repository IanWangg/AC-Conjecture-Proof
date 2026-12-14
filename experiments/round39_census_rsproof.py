#!/usr/bin/env python3
"""Round 39, track census: certificates for identities T = 1 in
    L = < a, b | a^2, u^5, v^2 >,  u = b^-1 a b a b a,  v = a B a B a b a B a B a b a B   (A = a^-1, B = b^-1)
that become visible in a finite-index subgroup U.  Generalises experiments/round39_census_bderiv.py (target
b^10, index 12) to any target word T in U, e.g. T = [a, b^5] = a b^5 a^-1 b^-5 with U of index 330.

Method (exact; free mode: everything is checked by free reduction in F(a,b)):
  1. L acts on the cosets of U (ACTION_FILE, from experiments/round39_census_act330.g; point 1 = U; the
     action is checked against the relators, and T must fix point 1).
  2. Reidemeister-Schreier with BFS transversal; every rewritten relator t_c R t_c^-1 carries a proof DAG
     (leaf = a conjugate of a relator of L; conj / inv / product nodes), as in bderiv.
  3. The goal: T rewritten in the Schreier generators, carried with a proof P such that
         val(goal) = expand(P) * T      (val substitutes the a,b-words of the generators).
  4. Tietze moves on the relators (eliminate a generator occurring once; shorten by substring replacement;
     dedup).  Every elimination is also substituted into the goal (inserted conjugates of the eliminating
     relator are prepended to P).
  5. The goal is reduced to the empty word by relator substitutions (goal = A w B, R = w c, |w| >= |c|
     -> A c^-1 B; P -> conj(A, R^-1) P), breadth-first.
  6. Then T = expand(P)^-1: the root of the certificate is inv(P).  The product is expanded and freely reduced
     here; experiments/round39_census_bcheck.py checks the written SLP independently (TARGET line).

Usage: python3 -B experiments/round39_census_rsproof.py [--use CERT] ACTION_FILE TARGET_WORD OUT_CERT
       --use CERT: add the relation proved by an earlier certificate (e.g. b^10 = 1) with its proof
       e.g. ... results/round39_census_act330.txt abbbbbABBBBB certificates/round39_census_ab5.slp
"""
import sys
from collections import deque

MODE = 'free'


def red(w):
    out = []
    for x in w:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    return out


def inv(w):
    return [-x for x in reversed(w)]


def parse(s):
    m = {'a': 1, 'A': -1, 'b': 2, 'B': -2}
    return [m[c] for c in s]


def show(w):
    m = {1: 'a', -1: 'A', 2: 'b', -2: 'B'}
    return ''.join(m[x] for x in w) if w else '1'


U = parse('Bababa')
V = parse('aBaBabaBaBabaB')
RELS = [parse('aa'), U * 5, V * 2]

USE = []
if '--use' in sys.argv:
    i = sys.argv.index('--use')
    USE.append(sys.argv[i + 1])
    del sys.argv[i:i + 2]
GROWTH = 0          # eliminations with larger growth only when neither a cheap elimination nor a shortening exists
ACTION, TARGET, OUT = sys.argv[1], parse(sys.argv[2]), (sys.argv[3] if len(sys.argv) > 3 else None)
txt = open(ACTION).read().replace('\\\n', '')
fields = {}
for line in txt.splitlines():
    t = line.split()
    if t:
        fields[t[0]] = [int(x) for x in t[1:]]
N = fields['N'][0]
perm = {1: [p - 1 for p in fields['PA']], 2: [p - 1 for p in fields['PB']]}
assert len(perm[1]) == N and len(perm[2]) == N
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
assert act(0, TARGET) == 0, "the target must fix the base point"

trans = {0: []}
dq = deque([0])
while dq:
    c = dq.popleft()
    for x in (1, 2, -2):
        d = perm[x][c]
        if d not in trans:
            trans[d] = trans[c] + [x]
            dq.append(d)
assert len(trans) == N, "action not transitive"

gid, gval = {}, {}
for c in range(N):
    for x in (1, 2):
        d = perm[x][c]
        w = red(trans[c] + [x] + inv(trans[d]))
        if w:
            gid[(c, x)] = len(gid) + 1
            gval[gid[(c, x)]] = w


def rewrite(c, w):
    out = []
    for x in w:
        if x > 0:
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
    out = []
    for g, r, e in fs:
        for x in list(g) + (RELS[r] if e > 0 else inv(RELS[r])) + inv(list(g)):
            if out and out[-1] == -x:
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


def substitute(word, s, r0):
    """replace s by W^-1 (r0 = s W); returns new word and the inserted proofs (in order)"""
    W = r0[0][1:]
    Winv = inv_g(W)
    neww, ins, pre = [], [], []
    for x in word:
        if x == s:
            ins.append(pconj(val(pre), pinv(r0[1])))
            neww.extend(Winv)
        elif x == -s:
            ins.append(pconj(val(pre + [x]), r0[1]))
            neww.extend(W)
        else:
            neww.append(x)
        pre.append(x)
    return gfr(neww), ins


def eliminate(rels, gens, goal, maxgrowth=None):
    """eliminate the generator whose substitution increases the total relator length least"""
    occ = {}
    for w, _ in rels:
        for x in w:
            occ[abs(x)] = occ.get(abs(x), 0) + 1
    best = None
    for i, (w, p) in enumerate(rels):
        cnt = {}
        for x in w:
            cnt[abs(x)] = cnt.get(abs(x), 0) + 1
        for s, c in cnt.items():
            if c == 1:
                growth = (len(w) - 2) * (occ[s] - 1) - len(w)
                key = (growth, len(w), psize(p))
                if best is None or key < best[0]:
                    best = (key, i, s)
    if best is not None and maxgrowth is not None and best[0][0] > maxgrowth:
        return None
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
    newrels = []
    for (w, p) in rest:
        if all(abs(x) != s for x in w):
            newrels.append((w, p))
            continue
        neww, ins = substitute(w, s, r0)
        rel = cyc((neww, pcat(*ins, p)))
        if rel[0]:
            newrels.append(rel)
    gw, gp = goal
    if any(abs(x) == s for x in gw):
        neww, ins = substitute(gw, s, r0)
        goal = (neww, pcat(*ins, gp))
    gens.discard(s)
    return newrels, goal


def shorten(rels):
    best = None
    for i, Ri in enumerate(rels):
        n = len(Ri[0])
        for orient in (0, 1):
            wi = Ri[0] if orient == 0 else inv_g(Ri[0])
            for k in range(n):
                rot = wi[k:] + wi[:k]
                for l in range(n, n // 2, -1):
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
    roti = rotate(Ri, k)
    c = roti[0][l:]
    Rj = rotate(rels[j], p)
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


def involution_normalize(rels, goal):
    """for generators g with a relator g^2: replace g^-1 by g and delete gg, in all relators and in the goal"""
    rg = {}
    for w, p in rels:
        if len(w) == 2 and w[0] == w[1]:
            g = abs(w[0])
            if g not in rg:
                rg[g] = ([g, g], p) if w[0] > 0 else rinv((w, p))
    if not rg:
        return rels, goal

    def norm(word, proof, is_goal):
        while True:
            word = gfr(word)
            i = next((i for i, x in enumerate(word) if -x in rg), None)
            if i is not None:
                g = -word[i]
                proof = pcat(pconj(val(word[:i]), rg[g][1]), proof)      # A g^-1 B -> A g B
                word = word[:i] + [g] + word[i + 1:]
                continue
            i = next((i for i in range(len(word) - 1) if word[i] == word[i + 1] and word[i] in rg), None)
            if i is not None:
                g = word[i]
                proof = pcat(pconj(val(word[:i]), pinv(rg[g][1])), proof)  # A g g B -> A B
                word = word[:i] + word[i + 2:]
                continue
            if not is_goal and len(word) >= 3 and word[0] == word[-1] and word[0] in rg:
                word, proof = rotate((word, proof), 1)
                continue
            return word, proof

    out = []
    for w, p in rels:
        if len(w) == 2 and w[0] == w[1] and abs(w[0]) in rg:
            out.append((w, p))
            continue
        nw, np_ = norm(w, p, False)
        nw, np_ = cyc((nw, np_))
        if nw:
            out.append((nw, np_))
    gw, gp = norm(goal[0], goal[1], True)
    return dedup(out), (gw, gp)


def load_slp(path):
    """an SLP certificate (as written by write_slp) -> (target word, proof DAG)"""
    nodes, target, root = {}, None, None
    wd = lambda x: [] if x == '1' else parse(x)
    for line in open(path):
        t = line.split()
        if not t or t[0].startswith('#') or t[0] == 'MODE':
            continue
        if t[0] == 'TARGET':
            target = wd(t[1])
        elif t[0] == 'ROOT':
            root = int(t[1])
        else:
            k, kind = int(t[0]), t[1]
            if kind == 'L':
                nodes[k] = ('leaf', tuple(wd(t[2])), int(t[3]), int(t[4]))
            elif kind == 'C':
                nodes[k] = ('conj', tuple(wd(t[2])), nodes[int(t[3])])
            elif kind == 'I':
                nodes[k] = ('inv', nodes[int(t[2])])
            else:
                nodes[k] = ('cat', tuple(nodes[int(x)] for x in t[2:]))
    return target, nodes[root]


def reduce_goal(goal, rels, slack=4, maxstates=300000):
    """BFS: goal = A w B, R = w c (rotation / inverse of a relator), |w| >= |c|  ->  A c^-1 B."""
    pieces = []
    for rel in rels:
        for rr in (rel, rinv(rel)):
            n = len(rr[0])
            for i in range(n):
                rot = rotate(rr, i)
                for l in range((n + 1) // 2, n + 1):
                    pieces.append((tuple(rot[0][:l]), rot[0][l:], rot[1]))
    start = tuple(goal[0])
    bound = len(start) + slack
    seen = {start: goal[1]}
    dq = deque([start])
    while dq:
        g = dq.popleft()
        p = seen[g]
        if not g:
            return p
        for w, c, rp in pieces:
            l = len(w)
            for i in range(len(g) - l + 1):
                if g[i:i + l] == w:
                    ng = tuple(gfr(list(g[:i]) + inv_g(c) + list(g[i + l:])))
                    if len(ng) <= bound and ng not in seen:
                        seen[ng] = pcat(pconj(val(list(g[:i])), pinv(rp)), p)
                        dq.append(ng)
                        if len(seen) > maxstates:
                            return None
    return None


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
        f.write(f"# Round 39 census: SLP certificate for {show(target)} = prod_i g_i R_r^e g_i^-1\n")
        f.write("# L = <a,b | R0, R1, R2>, R0 = aa, R1 = (Bababa)^5, R2 = (aBaBabaBaBabaB)^2  (A = a^-1, B = b^-1)\n")
        f.write("# node lines: 'k L g r e' = g R_r^e g^-1 ; 'k C h j' = h P_j h^-1 ; 'k I j' = P_j^-1 ;\n")
        f.write("#             'k T j1 j2 ...' = P_j1 P_j2 ... ; words in a,A,b,B ('1' = empty)\n")
        f.write("# generated by experiments/round39_census_rsproof.py; reduction in the free group F(a,b)\n")
        f.write("# checker: python3 -B experiments/round39_census_bcheck.py THIS_FILE\n")
        f.write("MODE free\n")
        f.write(f"TARGET {show(target)}\n")
        for ln in lines:
            f.write(ln + "\n")
        f.write(f"ROOT {ids[id(root)]}\n")
    return len(lines)


def main():
    rels = []
    for c in range(N):
        for r in range(3):
            w, c2 = rewrite(c, RELS[r])
            assert c2 == c
            rel = cyc((w, ('leaf', tuple(trans[c]), r, 1)))
            if rel[0]:
                rels.append(rel)
    for path in USE:
        t, pr = load_slp(path)
        assert expand_factors(factors(pr)) == red(t), "loaded certificate does not prove its target"
        tw, c2 = rewrite(0, t)
        assert c2 == 0, "a used relation must fix the base point"
        rel = cyc((tw, pr))
        print(f"using {path}: {show(t)} = 1, rewritten {' '.join(str(x) for x in rel[0])}")
        if rel[0]:
            rels.append(rel)
    gw, c2 = rewrite(0, TARGET)
    assert c2 == 0 and val(gw) == red(TARGET)
    goal = (gw, pcat())
    gens = set(gval)
    print(f"index {N}, {len(gens)} Schreier generators, {len(rels)} non-trivial rewritten relators; "
          f"target {show(TARGET)} -> goal of length {len(gw)}")
    step = 0
    while True:
        if len(rels) <= 120 or step % 25 == 0:
            rels = dedup(rels)
        r = eliminate(rels, gens, goal, GROWTH)
        if r is None:
            rels = dedup(rels)
            r = eliminate(rels, gens, goal, GROWTH)
        if r is None:
            r2 = shorten(rels) if len(rels) <= 80 else None
            if r2 is not None:
                rels = r2
            else:
                r = eliminate(rels, gens, goal, 400)
                if r is None:
                    break
                rels, goal = r
        else:
            rels, goal = r
        step += 1
        if step % 50 == 0:
            print(f"  step {step}: {len(gens)} generators, {len(rels)} relators, total length "
                  f"{sum(len(w) for w, _ in rels)}, goal length {len(goal[0])}", flush=True)
        if not goal[0]:
            break
    print(f"Tietze moves: {step}; {len(gens)} generators, {len(rels)} relators, goal length {len(goal[0])}")
    for (w, p) in sorted(rels, key=lambda r: len(r[0]))[:30]:
        print("   ", ' '.join(('' if x > 0 else '-') + 'S' + str(abs(x)) for x in w), f"  [proof size {psize(p)}]")
    print("    goal:", ' '.join(('' if x > 0 else '-') + 'S' + str(abs(x)) for x in goal[0]))
    if goal[0]:
        rels, goal = involution_normalize(rels, goal)
        print("    after involution normalisation: goal", ' '.join(('' if x > 0 else '-') + 'S' + str(abs(x)) for x in goal[0]),
              f"; {len(rels)} relators")
    P = reduce_goal(goal, rels) if goal[0] else goal[1]
    assert P is not None, "goal not reduced to the empty word"
    root = pinv(P)
    print("expanded size of the derivation:", psize(root))
    fs = factors(root)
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
          f"max conjugator length {max((len(g) for g, r, e in cert), default=0)}")
    ok = expand_factors(cert) == red(TARGET)
    print(f"reduction of the product equals {show(red(TARGET))}:", ok)
    assert ok
    if OUT:
        n = write_slp(root, OUT, red(TARGET))
        print(f"SLP certificate with {n} nodes written to {OUT}")


if __name__ == '__main__':
    main()
