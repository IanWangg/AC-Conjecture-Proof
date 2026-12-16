"""Round 53 twfam: independent (GAP-free) check of the certificate that t2 = XXXXYXXXXYxyxxxxyxY is a third partner of
NO member of W_t (any of its four frames).  The certificate gives permutations A, B (images of a, b).  We check
  A^5 = 1, B^2 = 1, r1(A, B) = 1 with r1 = rho5phi(t2)   (so a, b -> A, B is a quotient of Gbar_5 / <<r1>>),
and for each frame beta (with d2 = beta^-1(c5)) and each admissible abelian data row (eps3, e2):
  an invariant of conjugacy in the stabiliser (in Sym(n)) of a block system of <A, B> differs for D^eps3 and C^e2,
  D = rho5phi(d2), C = rho5(c5) (the invariant: multiset over block cycles of (length l, cycle type of g^l on a block)),
so D^eps3 and C^e2 are not conjugate in <A, B>; by the necessity half of the criterion
(research/round-53-twfam.md, Section 4) no member w of W_t has beta(w) in C_5.
usage: python3 round53_twfam_infcheck.py CERTFILE"""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import round53_twfam_lib as L

def parse(fn):
    txt = open(fn).read().replace('\\\n', '')
    A = [int(v) - 1 for v in re.search(r'^A \[(.*?)\]', txt, re.M | re.S).group(1).replace('\n', ' ').split(',')]
    B = [int(v) - 1 for v in re.search(r'^B \[(.*?)\]', txt, re.M | re.S).group(1).replace('\n', ' ').split(',')]
    return A, B
def mul(p, q):  # first p then q (GAP convention: i^(pq) = (i^p)^q)
    return [q[p[i]] for i in range(len(p))]
def pinv(p):
    r = [0] * len(p)
    for i, j in enumerate(p): r[j] = i
    return r
def ident(n): return list(range(n))
def ppow(p, e):
    n = len(p); r = ident(n); b = p if e >= 0 else pinv(p)
    for _ in range(abs(e)): r = mul(r, b)
    return r
def word_perm(w, m, A, B):
    """image of an F2 word under m in {'rho5phi', 'rho5'}, then a -> A, b -> B"""
    Ai, n = pinv(A), len(A)
    img = {'rho5phi': {'x': [B, A, A], 'X': [Ai, Ai, B], 'y': [A], 'Y': [Ai]},
           'rho5': {'x': [A], 'X': [Ai], 'y': [B], 'Y': [B]}}[m]
    r = ident(n)
    for c in w:
        for g in img[c]: r = mul(r, g)
    return r
def min_block(gens, n, x):
    """minimal block of imprimitivity of <gens> containing {0, x} (union-find closure)"""
    par = list(range(n))
    def f(i):
        while par[i] != i: par[i] = par[par[i]]; i = par[i]
        return i
    def union(i, j):
        i, j = f(i), f(j)
        if i == j: return False
        par[max(i, j)] = min(i, j); return True
    union(0, x); queue = [(0, x)]
    while queue:
        i, j = queue.pop()
        for g in gens:
            if union(g[i], g[j]): queue.append((g[i], g[j]))
    cls = {}
    for i in range(n): cls.setdefault(f(i), []).append(i)
    return sorted(cls.values())
def wreath_invariant(p, blocks):
    """conjugacy invariant in the stabiliser of the block system: multiset of (l, cycle type of p^l on a block)"""
    bi = {}
    for k, bl in enumerate(blocks):
        for i in bl: bi[i] = k
    seen, out = set(), []
    for k, bl in enumerate(blocks):
        if k in seen: continue
        cyc, kk = [], k
        while kk not in seen:
            seen.add(kk); cyc.append(kk); kk = bi[p[blocks[kk][0]]]
        l = len(cyc); q = ppow(p, l); bset = set(bl)
        sub = {i: q[i] for i in bl}
        assert all(sub[i] in bset for i in bl)
        loc = {v: j for j, v in enumerate(bl)}
        out.append((l, ctype([loc[sub[i]] for i in bl])))
    return tuple(sorted(out))
def ctype(p):
    seen, out = [False] * len(p), []
    for i in range(len(p)):
        if not seen[i]:
            l, j = 0, i
            while not seen[j]: seen[j] = True; j = p[j]; l += 1
            out.append(l)
    return tuple(sorted(out))
if __name__ == '__main__':
    A, B = parse(sys.argv[1]); n = len(A)
    T2 = 'XXXXYXXXXYxyxxxxyxY'
    assert sorted(A) == list(range(n)) and sorted(B) == list(range(n))
    assert ppow(A, 5) == ident(n) and ppow(B, 2) == ident(n), 'not a quotient of Z/5 * Z/2'
    assert word_perm(T2, 'rho5phi', A, B) == ident(n), 'r1 not killed'
    frames = [('xxxy', 'YXXYXXXYXXXYXXX', 'xyxxx', 'XXXYXXXXYXXXXY'), ('YXXX', 'xxxyxxxyxxxyxxy', 'XYXXX', 'xxxyxxxxyxxxxy'),
              ('xxy', 'YXXYXXYXXYXXX', 'YXXXX', 'xxxxyxxxxyx'), ('YXX', 'xxxyxxyxxyxxy', 'yxxxx', 'XXXXYXXXXYX')]
    Cp = word_perm(L.C5, 'rho5', A, B)
    systems = []
    for x in range(1, n):
        bs = min_block([A, B], n, x)
        if 1 < len(bs) < n and bs not in systems: systems.append(bs)
    print('block systems from minimal blocks:', sorted(set(len(b[0]) for b in systems)))
    allok = True
    for X, Y, IX, IY in frames:
        assert L.apply((X, Y), IX) == 'x' and L.apply((X, Y), IY) == 'y'
        bt2 = L.cred(L.apply((X, Y), T2))
        rot = lambda u, v: len(u) == len(v) and u in v + v
        assert rot(bt2, 'xxxxxyy') or rot(bt2, L.cred(L.inv('xxxxxyy'))), 'frame does not send t2 to T^{+-1}'
        d2 = L.red(L.apply((IX, IY), L.C5)); a, at = L.ab(d2), L.ab(T2)
        rows = set()
        for e3 in (1, -1):
            for k in range(-8, 9):
                v = (e3 * a[0] + k * at[0], e3 * a[1] + k * at[1])
                if v in [(7, 3), (-7, -3), (3, 1), (-3, -1)]:
                    m = (2 * v[0] + v[1], v[0]); rows.add((e3, 2 * m[0] - 5 * m[1]))
        Dp = word_perm(d2, 'rho5phi', A, B)
        for e3, e2 in sorted(rows):
            g1, g2 = ppow(Dp, e3), ppow(Cp, e2)
            ok = ctype(g1) != ctype(g2); how = 'cycle type' if ok else None
            if not ok:
                for bs in systems:
                    if wreath_invariant(g1, bs) != wreath_invariant(g2, bs):
                        ok, how = True, f'block system with blocks of size {len(bs[0])}'; break
            allok &= ok
            print(f'frame ({X}, {Y}) data (eps3, e2) = ({e3}, {e2}): not conjugate in <A, B>: {ok} (invariant: {how})')
    print('degree', n, '; A^5 = B^2 = r1 = 1 verified;', 'ALL FRAMES SEPARATED (conjugacy invariants of the block-system stabiliser)' if allok else 'INCONCLUSIVE for some row')
