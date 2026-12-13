#!/usr/bin/env python3
"""Round 33, track e977: shared helpers (word arithmetic, Whitehead normalisation with explicit automorphisms,
symmetry groups Sym(w) of cyclic words, certificate replay and runs).

Automorphisms are dicts {'x': word, 'X': ..., 'y': ..., 'Y': ...} (as in round28_finiteness_bridgecheck.mk).
compose(m1, m2) = "first m1, then m2", i.e. subst(w, compose(m1, m2)) = subst(subst(w, m1), m2).
Matrices: columns are the exponent vectors of the images of x and y (convention of Rounds 24-32).
"""
import sys, json
sys.path.insert(0, '/home/user/ac-conjecture-proof/experiments')
from round28_finiteness_bridgecheck import red, inv, cycred, canon, subst, mk, WH, PERM, classify, apply_move, minimal_set

IDM = mk('x', 'y')
GENS = WH + PERM


def compose(m1, m2):
    return mk(subst(m1['x'], m2), subst(m1['y'], m2))


def mat(a):
    ev = lambda w: (w.count('x') - w.count('X'), w.count('y') - w.count('Y'))
    (p, r), (q, s) = ev(a['x']), ev(a['y'])
    return ((p, q), (r, s))


def mmul(A, B):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)) for i in range(2))


def mneg(A):
    return tuple(tuple(-v for v in r) for r in A)


def minv(A):
    (a, b), (c, d) = A
    det = a * d - b * c
    return ((d * det, -b * det), (-c * det, a * det))


def _inv_gen(g):
    for h in GENS:
        if subst(subst('x', g), h) == 'x' and subst(subst('y', g), h) == 'y':
            return h
    for h1 in GENS:
        for h2 in GENS:
            h = compose(h1, h2)
            if subst(subst('x', g), h) == 'x' and subst(subst('y', g), h) == 'y':
                return h
    raise ValueError


GINV = [_inv_gen(g) for g in GENS]


def is_id(a):
    return a['x'] == 'x' and a['y'] == 'y'


def minimise_with_inverse(w):
    """returns (m, a, ai) with m = cycred(a(w)) Whitehead-minimal and ai = a^{-1}"""
    w = cycred(w)
    a, ai = IDM, IDM
    while True:
        best = None
        for g, gi in zip(GENS[:8], GINV[:8]):
            nw = cycred(subst(w, g))
            if len(nw) < len(w) and (best is None or len(nw) < len(best[0])):
                best = (nw, g, gi)
        if best is None:
            return w, a, ai
        w = best[0]
        a = compose(a, best[1])
        ai = compose(best[2], ai)


def level_graph(m, cap=200000):
    """BFS over the Whitehead-minimal level of m. Returns dict canon -> (word, alpha, alpha_inv) with
    alpha(m) ~ word^{+-1}, and the list of loop automorphisms sigma (sigma(m) ~ m^{+-1})."""
    m = cycred(m)
    L = len(m)
    seen = {canon(m): (m, IDM, IDM)}
    order = [canon(m)]
    loops = []
    i = 0
    while i < len(order):
        k = order[i]
        i += 1
        u, a, ai = seen[k]
        for g, gi in zip(GENS, GINV):
            v = cycred(subst(u, g))
            if len(v) != L:
                continue
            kv = canon(v)
            if kv not in seen:
                seen[kv] = (v, compose(a, g), compose(gi, ai))
                order.append(kv)
                if len(seen) > cap:
                    raise RuntimeError('level overflow')
            else:
                # loop: sigma = alpha_v^{-1} o g o alpha_u
                vv, b, bi = seen[kv]
                s = compose(compose(a, g), bi)
                loops.append(s)
    return seen, loops


def sym_group(m):
    """matrix group mu(Sym(m)) (Sym = automorphisms with sigma(m) ~ m^{+-1}), with one automorphism per matrix."""
    seen, loops = level_graph(m)
    reps = {mat(IDM): IDM}
    gens = {}
    for s in loops:
        M = mat(s)
        if M not in gens:
            gens[M] = s
    # closure (finite for non-torus words; guard)
    frontier = list(reps.items())
    while frontier:
        nf = []
        for M, a in frontier:
            for G, g in gens.items():
                P = mat(compose(a, g))
                if P not in reps:
                    reps[P] = compose(a, g)
                    nf.append((P, reps[P]))
                    if len(reps) > 48:
                        return reps, seen, True
        frontier = nf
    return reps, seen, False


def load_states(fn):
    c = json.load(open(fn))
    t = [red(w) for w in c['start']]
    st = [tuple(t)]
    for mv in c['moves']:
        apply_move(t, mv)
        st.append(tuple(t))
    return c, st


def runs_of(states):
    keys = [tuple(canon(cycred(w)) for w in s) for s in states]
    runs, i, n = [], 0, len(states)
    while i < n - 1:
        if keys[i] == keys[i + 1]:
            i += 1
            continue
        if keys[i][0] == keys[i + 1][0]:
            j = 0
        elif keys[i][1] == keys[i + 1][1]:
            j = 1
        else:
            i += 1
            continue
        k = i
        while k < n - 1 and keys[k + 1][j] == keys[i][j]:
            k += 1
        runs.append((j, i, k))
        i = k
    return runs


def is_conj_pm_free(u, v):
    """u ~ v^{+-1} in the free group (cyclic words)"""
    return canon(cycred(u)) == canon(cycred(v))
