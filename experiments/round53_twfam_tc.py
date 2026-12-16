"""Round 53 twfam: GAP-free Todd-Coxeter (HLT with coincidence processing) for |Gbar_5 / <<r1>>|, r1 = rho5phi(t2),
and the D10 conjugacy check for t2 = XXXXYXXYXXYXXYXXY (second check of the GAP computation in round53_twfam_central.py).
usage: python3 round53_twfam_tc.py t2 [t2 ...]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import round53_twfam_lib as L
INV = {0: 1, 1: 0, 2: 2}           # generators: 0 = a, 1 = a^-1, 2 = b (b = b^-1)
def rel_word(w):
    """rho5phi image of an F2 word as a list of generator indices (x -> b a a, X -> A A b, y -> a, Y -> A)"""
    out = []
    for c in w: out += {'x': [2, 0, 0], 'X': [1, 1, 2], 'y': [0], 'Y': [1]}[c]
    # free reduction (a A, A a, b b)
    st = []
    for g in out:
        if st and st[-1] == INV[g]: st.pop()
        else: st.append(g)
    return st
def todd_coxeter(rels, limit=2_000_000):
    def fred(w):   # relators are freely reduced first (the deduction step assumes reduced relators)
        st = []
        for g in w:
            if st and st[-1] == INV[g]: st.pop()
            else: st.append(g)
        return st
    rels = [fred(r) for r in rels]
    table = [[None] * 3]; p = [0]; live = 1
    def find(c):
        while p[c] != c: p[c] = p[p[c]]; c = p[c]
        return c
    def coinc(c1, c2):
        # coincidence processing as in Holt, Eick, O'Brien, Handbook of CGT, Section 5.1 (COINCIDENCE / MERGE)
        nonlocal live
        q = [(c1, c2)]
        while q:
            u, v = q.pop(); u, v = find(u), find(v)
            if u == v: continue
            if u > v: u, v = v, u
            p[v] = u; live -= 1
            for g in range(3):
                w = table[v][g]
                if w is None: continue
                wi = INV[g]
                if table[w][wi] == v: table[w][wi] = None
                mu, nu = find(u), find(w)
                if table[mu][g] is not None:
                    q.append((nu, table[mu][g]))
                elif table[nu][wi] is not None:
                    q.append((mu, table[nu][wi]))
                else:
                    table[mu][g] = nu; table[nu][wi] = mu
    def define(c, g):
        nonlocal live
        n = len(table); table.append([None] * 3); p.append(n); live += 1
        table[c][g] = n; table[n][INV[g]] = c
        return n
    def scan_and_fill(c, rel):
        f, b, i, j = c, c, 0, len(rel) - 1
        while True:
            while i <= j and table[f][rel[i]] is not None: f = table[f][rel[i]]; i += 1
            if i > j:
                if f != c: coinc(f, c)
                return
            while j >= i and table[b][INV[rel[j]]] is not None: b = table[b][INV[rel[j]]]; j -= 1
            if j < i: coinc(f, b); return
            if i == j:
                table[f][rel[i]] = b; table[b][INV[rel[i]]] = f; return
            define(f, rel[i])
    c = 0
    while c < len(table):
        if find(c) == c:
            for rel in rels:
                if find(c) != c: break
                scan_and_fill(c, rel)
            if find(c) == c:
                for g in range(3):
                    if table[c][g] is None: define(c, g)
        if len(table) > limit: raise RuntimeError('coset limit')
        c += 1
    reps = sorted({find(i) for i in range(len(table))})
    idx = {r: k for k, r in enumerate(reps)}
    perm = {g: [idx[find(table[r][g])] for r in reps] for g in range(3)}
    return len(reps), perm
def word_perm(gl, perm):
    n = len(perm[0]); r = list(range(n))
    for g in gl: r = [perm[g][i] for i in r]
    return r
if __name__ == '__main__' and not (len(sys.argv) > 1 and sys.argv[1] == '--census'):
    for t2 in sys.argv[1:]:
        r1 = rel_word(t2)
        n, perm = todd_coxeter([[0] * 5, [2, 2], r1])
        print(f't2 = {t2}: |r1| = {len(r1)} letters; |Gbar_5/<<r1>>| = {n}')
        A, B = perm[0], perm[2]
        # regular action: n points. element order / conjugacy via the regular representation
        def wp(w): return word_perm(rel_word(w), perm)
        def wp5(w):   # rho5 image (x -> a, y -> b)
            gl = []
            for c in w: gl += {'x': [0], 'X': [1], 'y': [2], 'Y': [2]}[c]
            return word_perm(gl, perm)
        # group elements = images of coset 0 under words: in the regular action, element g <-> permutation; conjugacy by brute force
        elems = {}; frontier = [tuple(range(n))]; elems[tuple(range(n))] = True
        while frontier:
            g = frontier.pop()
            for h in (A, B):
                gh = tuple(h[i] for i in g)
                if gh not in elems: elems[gh] = True; frontier.append(gh)
        G = list(elems)
        def conj(g, h):
            gi = [0] * n
            for i, v in enumerate(g): gi[v] = i
            return tuple(gi[h[g_i]] for g_i in range(n)) if False else tuple(g[h[gi[i]]] for i in range(n))
        def is_conj(u, v):
            return any(conj(g, u) == tuple(v) for g in G)
        C = wp5(L.C5)
        specs = [l.split(':') for l in open(os.path.join(os.path.dirname(__file__), '..', 'results', 'round53_twfam_p5specs.txt')).read().split() if l.startswith(t2 + ':')]
        for _, X, Y, IX, IY in specs:
            d2 = L.red(L.apply((IX, IY), L.C5)); a, at = L.ab(d2), L.ab(t2)
            D = wp(d2)
            for e3 in (1, -1):
                for k in range(-8, 9):
                    v = (e3 * a[0] + k * at[0], e3 * a[1] + k * at[1])
                    if v in [(7, 3), (-7, -3), (3, 1), (-3, -1)]:
                        m = (2 * v[0] + v[1], v[0]); e2 = 2 * m[0] - 5 * m[1]
                        def pw(q, e):
                            r = list(range(n)); qq = q if e > 0 else [q.index(i) for i in range(n)]
                            for _ in range(abs(e)): r = [qq[i] for i in r]
                            return r
                        print(f'   frame ({X}, {Y}) ab w = {v} (eps3 = {e3}, k = {k}, e2 = {e2}): |G| = {len(G)}, '
                              f'D^eps3 ~ C^e2 in Gbar_5/H: {is_conj(tuple(pw(D, e3)), tuple(pw(C, e2)))}')

# ---------------------------------------------------------------------------------------------------------------------
# Second part (census, Theorem C both sides): python3 round53_twfam_tc.py --census SPECFILE [t2 ...]
# For each t2 and side i (1: rho5, 2: rho5phi) the side group Gbar_5/H_i is enumerated (Todd-Coxeter, regular action);
# for every frame and data row the conjugacy D_i^eps3 ~ C^e_i is tested by brute force.  When the side group is A5
# (Schur multiplier Z/2) the central extension Gt_i = <a, b | a^5, b^2, [a, r], [b, r]> is enumerated instead and
# D_i^eps3 r^k ~ C^e_i is tested there.
def rel_word5(w):
    out = []
    for c in w: out += {'x': [0], 'X': [1], 'y': [2], 'Y': [2]}[c]
    st = []
    for g in out:
        if st and st[-1] == INV[g]: st.pop()
        else: st.append(g)
    return st
def census(specfile, only):
    import round53_twfam_census as CEN
    specs = {}
    for ln in open(specfile):
        if ln.startswith('SPEC'):
            t2, X, Y, IX, IY, P = ln.split()[1].split(':'); specs.setdefault(t2, []).append((X, Y, IX, IY, int(P)))
    for t2, frs in specs.items():
        if only and t2 not in only: continue
        res = {}
        for side, rw in ((1, rel_word5), (2, rel_word)):
            r = rw(t2)
            try:
                n, perm = todd_coxeter([[0] * 5, [2, 2], r], limit=300000)
            except RuntimeError:
                res[side] = None; print(f'{t2} side {side}: enumeration exceeded the limit'); continue
            central = False
            if n == 60:   # A5: use the central extension Gt (commutator relators [a, r], [b, r])
                rinv = [INV[g] for g in reversed(r)]
                ca = [1] + rinv + [0] + r          # a^-1 r^-1 a r
                cb = [2] + rinv + [2] + r          # b r^-1 b r
                n, perm = todd_coxeter([[0] * 5, [2, 2], ca, cb], limit=2000000); central = True
            res[side] = (n, perm, central, r)
            print(f'{t2} side {side}: |group| = {n}' + (' (central extension Gbar_5/[Gbar_5, H_1])' if central else ''), flush=True)
        for (X, Y, IX, IY, P) in frs:
            c = L.C5 if P == 5 else L.C7
            d2 = L.red(L.apply((IX, IY), c))
            for (e3, k, e1, e2) in CEN.rows_of(d2, t2):
                verdict = []
                for side, rw, e in ((1, rel_word5, e1), (2, rel_word, e2)):
                    if res[side] is None: verdict.append('?'); continue
                    n, perm, central, r = res[side]
                    G = group_elems(perm, n)
                    De = powp(word_perm(rw(d2), perm), e3)              # D^eps3, then times r^k (= rho(d2^eps3 t2^k))
                    if central: De = mulp(De, powp(word_perm(r, perm), k))
                    Cp = word_perm(rel_word5(L.C5), perm)
                    verdict.append(str(is_conj(G, De, powp(Cp, e))))
                print(f'   frame ({X}, {Y}) row (eps3, k, e1, e2) = ({e3}, {k}, {e1}, {e2}): side 1 {verdict[0]}, side 2 {verdict[1]}')
def mulp(p, q): return [q[i] for i in p]
def powp(q, e):
    n = len(q); r = list(range(n)); qq = q if e >= 0 else [q.index(i) for i in range(n)]
    for _ in range(abs(e)): r = [qq[i] for i in r]
    return r
def group_elems(perm, n):
    A, B = perm[0], perm[2]; elems = {tuple(range(n))}; frontier = [tuple(range(n))]
    while frontier:
        g = frontier.pop()
        for h in (A, B):
            gh = tuple(h[i] for i in g)
            if gh not in elems: elems.add(gh); frontier.append(gh)
    return list(elems)
def is_conj(G, u, v):
    n = len(u); u = list(u); v = tuple(v)
    for g in G:
        gi = [0] * n
        for i, x in enumerate(g): gi[x] = i
        if tuple(g[u[gi[i]]] for i in range(n)) == v: return True
    return False
if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == '--census':
    census(sys.argv[2], set(sys.argv[3:]))
