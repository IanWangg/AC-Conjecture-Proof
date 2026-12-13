#!/usr/bin/env python3
"""Round 29 (dimzero): the Delannoy category Perm(Aut(R,<), principal measure) in the orbit basis.

Model (Harman-Snowden-Snyder, arXiv:2211.15392, Sections 2-3, 9):
  * objects: formal sums of "words" w in {0,1}^k; the word w stands for C(R^{#1's in w}) (letter 0 = the
    unit object, letter 1 = C(R)).  C(R^a) (x) C(R^b) = C(R^{a+b}).
  * a morphism C(R^A) -> C(R^B) is a G-invariant Schwartz kernel K(a,b) on R^A x R^B; the G-orbits on
    R^A x R^B are the WEAK ORDERS (ordered set partitions) of the labelled coordinates
    ('s',i) (source) and ('t',j) (target).  We use the orbit basis [O] = indicator of the orbit O.
  * composition (g o f)(a,c) = int_b K_f(a,b) K_g(b,c) db, with the principal measure
    mu(I_1^(n_1) x ... x I_r^(n_r)) = (-1)^(n_1+...+n_r) (HSS Section 3.2).  For orbits O_f (on A u B) and
    O_g (on B u C) the fibre over (a,c) is a union of G(a,c)-orbits, one for each weak order T on A u B u C
    restricting to O_f, O_g and to the orbit O of (a,c); T is UNIQUE if it exists (a weak order is determined
    by its restrictions to pairs).  Its measure is (-1)^(number of T-blocks consisting of B-points only).
    Hence  [O_g] o [O_f] = sum_T (-1)^{#B-only blocks of T} [T restricted to A u C].
  * tensor product of kernels: the indicator of O_f x O_g decomposes into all "ruffles" (shuffles with
    collisions) of the two weak orders.
  * symmetry: permutation of coordinates; identity = indicator of the diagonal = sum over weak orders.

Everything is exact over Z; polynomial coefficients (in unknown structure constants) are dicts
{monomial (sorted tuple of variable indices): int}.

This file is the library + self-tests (`python3 -B round29_dimzero_delannoy.py --test`).
"""
import sys
import itertools
from collections import defaultdict
from functools import lru_cache

# ------------------------------------------------------------------ polynomials


def padd_into(R, P, s=1):
    for k, v in P.items():
        nv = R.get(k, 0) + s * v
        if nv:
            R[k] = nv
        elif k in R:
            del R[k]


def pmul(P, Q):
    R = defaultdict(int)
    for m1, c1 in P.items():
        for m2, c2 in Q.items():
            R[tuple(sorted(m1 + m2)) if m1 and m2 else (m1 or m2)] += c1 * c2
    return {k: v for k, v in R.items() if v}


def pconst(c):
    return {(): c} if c else {}


def pvar(i):
    return {(i,): 1}


def pscale(P, c):
    return {k: c * v for k, v in P.items()} if c else {}

# ------------------------------------------------------------------ weak orders


def weak_orders(pts):
    """All ordered set partitions of the list pts, as tuples of sorted tuples."""
    pts = list(pts)
    n = len(pts)
    if n == 0:
        yield ()
        return
    # assign each point a level; levels must be onto 0..r-1
    for r in range(1, n + 1):
        for lv in itertools.product(range(r), repeat=n):
            if len(set(lv)) != r:
                continue
            blocks = [[] for _ in range(r)]
            for p, l in zip(pts, lv):
                blocks[l].append(p)
            yield tuple(tuple(sorted(b)) for b in blocks)


@lru_cache(maxsize=None)
def _pat_top(u, v):
    """Merges of a_0<..<a_{u-1} and c_0<..<c_{v-1} with collisions, listed TOP-DOWN."""
    if u == 0 and v == 0:
        return ((),)
    out = []
    if u > 0:
        out.extend(((u - 1, -1),) + rest for rest in _pat_top(u - 1, v))
    if v > 0:
        out.extend(((-1, v - 1),) + rest for rest in _pat_top(u, v - 1))
    if u > 0 and v > 0:
        out.extend(((u - 1, v - 1),) + rest for rest in _pat_top(u - 1, v - 1))
    return tuple(out)


@lru_cache(maxsize=None)
def ruffle_patterns(u, v):
    """All merges (bottom-up) of two increasing sequences allowing collisions; each pattern is a tuple of
    pairs (i or -1, j or -1).  Their number is the Delannoy number D(u, v)."""
    return tuple(tuple(reversed(p)) for p in _pat_top(u, v))


def merge(seqA, seqC):
    """All ruffles of two block sequences (tuples of tuples)."""
    res = []
    for pat in ruffle_patterns(len(seqA), len(seqC)):
        blocks = []
        for i, j in pat:
            b = ()
            if i >= 0:
                b = b + seqA[i]
            if j >= 0:
                b = b + seqC[j]
            blocks.append(tuple(sorted(b)))
        res.append(tuple(blocks))
    return res

# ------------------------------------------------------------------ morphisms (single words)


class Mor:
    """Linear combination of orbits src -> tgt (words); terms: {weak order: poly}."""
    __slots__ = ('src', 'tgt', 'terms')

    def __init__(self, src, tgt, terms=None):
        self.src, self.tgt = tuple(src), tuple(tgt)
        self.terms = {} if terms is None else terms

    def copy(self):
        return Mor(self.src, self.tgt, {k: dict(v) for k, v in self.terms.items()})

    def add_into(self, other, s=1):
        assert self.src == other.src and self.tgt == other.tgt, (self.src, self.tgt, other.src, other.tgt)
        for k, v in other.terms.items():
            cur = self.terms.get(k)
            if cur is None:
                cur = {}
                self.terms[k] = cur
            padd_into(cur, v, s)
            if not cur:
                del self.terms[k]
        return self

    def scale(self, P):
        R = {}
        for k, v in self.terms.items():
            w = pmul(v, P)
            if w:
                R[k] = w
        return Mor(self.src, self.tgt, R)

    def is_zero(self):
        return not self.terms


def points(src, tgt):
    return [('s', i) for i, x in enumerate(src) if x] + [('t', j) for j, x in enumerate(tgt) if x]


def orbit_basis(src, tgt):
    return list(weak_orders(points(src, tgt)))


def _split(order, mid_tag):
    """Split a weak order (on points tagged 'x' and mid_tag) into anchors/gaps.
    Returns (midblocks, anchors_other, gaps_other):
      midblocks[i]  = sorted tuple of mid indices in the i-th mid-containing block,
      anchors_other[i] = sorted tuple of other points in that block,
      gaps_other[g] = list of blocks (other points only) strictly between anchor g-1 and anchor g."""
    midblocks, anchors, gaps = [], [], [[]]
    for b in order:
        mids = tuple(p[1] for p in b if p[0] == mid_tag)
        oth = tuple(p for p in b if p[0] != mid_tag)
        if mids:
            midblocks.append(tuple(sorted(mids)))
            anchors.append(oth)
            gaps.append([])
        else:
            gaps[-1].append(oth)
    return tuple(midblocks), anchors, gaps


_split_cache = {}


def split_cached(order, mid_tag):
    key = (order, mid_tag)
    r = _split_cache.get(key)
    if r is None:
        r = _split(order, mid_tag)
        if len(_split_cache) < 2000000:
            _split_cache[key] = r
    return r


def amalgamate(pf, pg):
    """pf: weak order on ('s',a) [A] and ('t',b) [B]; pg: on ('s',b) [B] and ('t',c) [C].
    Returns list of (order on ('s',a),('t',c), sign)."""
    mf, anchA, gapsA = split_cached(pf, 't')
    mg, anchC, gapsC = split_cached(pg, 's')
    if mf != mg:
        return []
    r = len(mf)
    sign = 1
    for i in range(r):
        if not anchA[i] and not anchC[i]:
            sign = -sign
    # per gap: merges
    per_gap = [merge(tuple(gapsA[g]), tuple(gapsC[g])) for g in range(r + 1)]
    out = []
    for choice in itertools.product(*per_gap):
        blocks = []
        for g in range(r + 1):
            blocks.extend(choice[g])
            if g < r:
                b = anchA[g] + anchC[g]
                if b:
                    blocks.append(tuple(sorted(b)))
        out.append((tuple(blocks), sign))
    return out


_amal_cache = {}


def amalgamate_cached(pf, pg):
    key = (pf, pg)
    r = _amal_cache.get(key)
    if r is None:
        r = amalgamate(pf, pg)
        if len(_amal_cache) < 3000000:
            _amal_cache[key] = r
    return r


def compose(g, f):
    """g o f for f: A -> B, g: B -> C (single words)."""
    assert f.tgt == g.src, (f.tgt, g.src)
    # group g's terms by their B-restriction for quick matching
    gidx = defaultdict(list)
    for pg, cg in g.terms.items():
        mg = split_cached(pg, 's')[0]
        gidx[mg].append((pg, cg))
    R = {}
    for pf, cf in f.terms.items():
        mf = split_cached(pf, 't')[0]
        for pg, cg in gidx.get(mf, ()):
            prod = None
            for order, sgn in amalgamate_cached(pf, pg):
                if prod is None:
                    prod = pmul(cf, cg)
                cur = R.get(order)
                if cur is None:
                    cur = {}
                    R[order] = cur
                padd_into(cur, prod, sgn)
                if not cur:
                    del R[order]
    return Mor(f.src, g.tgt, R)


def relabel(order, shift_s, shift_t):
    return tuple(tuple(sorted((p[0], p[1] + (shift_s if p[0] == 's' else shift_t)) for p in b)) for b in order)


def tensor(f, g):
    a, b = len(f.src), len(f.tgt)
    R = {}
    for pf, cf in f.terms.items():
        for pg, cg in g.terms.items():
            pg2 = relabel(pg, a, b)
            prod = pmul(cf, cg)
            for order in merge(pf, pg2):
                cur = R.get(order)
                if cur is None:
                    cur = {}
                    R[order] = cur
                padd_into(cur, prod, 1)
                if not cur:
                    del R[order]
    return Mor(f.src + g.src, f.tgt + g.tgt, R)


def identity(w):
    """Identity of word w = indicator of the diagonal = sum over weak orders of the coordinates."""
    idx = [i for i, x in enumerate(w) if x]
    R = {}
    for T in weak_orders(idx):
        order = tuple(tuple(sorted([('s', i) for i in blk] + [('t', i) for i in blk])) for blk in T)
        R[order] = pconst(1)
    return Mor(w, w, R)


def perm_mor(w, perm):
    """Permutation of tensor factors: factor i of the source goes to position perm[i]."""
    tgt = [None] * len(w)
    for i, x in enumerate(w):
        tgt[perm[i]] = x
    idx = [i for i, x in enumerate(w) if x]
    R = {}
    for T in weak_orders(idx):
        order = tuple(tuple(sorted([('s', i) for i in blk] + [('t', perm[i]) for i in blk])) for blk in T)
        R[order] = pconst(1)
    return Mor(w, tuple(tgt), R)


def single(src, tgt, order, c=1):
    return Mor(src, tgt, {order: pconst(c)})

# ------------------------------------------------------------------ block morphisms on a sum of words


class Obj:
    def __init__(self, summands, name=''):
        self.summands = [tuple(s) for s in summands]
        self.name = name


def tensor_words(ws):
    out = ()
    for w in ws:
        out = out + w
    return out


class BMor:
    """Block morphism X^{(x)a} -> X^{(x)b}; blocks {(I, J): Mor} with I, J tuples of summand indices."""

    def __init__(self, X, a, b, blocks=None):
        self.X, self.a, self.b = X, a, b
        self.blocks = {} if blocks is None else blocks

    def __add__(self, other):
        R = {k: v.copy() for k, v in self.blocks.items()}
        for k, v in other.blocks.items():
            if k in R:
                R[k].add_into(v)
            else:
                R[k] = v.copy()
        return BMor(self.X, self.a, self.b, R)

    def __sub__(self, other):
        R = {k: v.copy() for k, v in self.blocks.items()}
        for k, v in other.blocks.items():
            if k in R:
                R[k].add_into(v, -1)
            else:
                R[k] = v.scale(pconst(-1))
        return BMor(self.X, self.a, self.b, R)


def bcompose(G, F):
    assert F.b == G.a
    gidx = defaultdict(list)
    for (J, K), g in G.blocks.items():
        gidx[J].append((K, g))
    R = {}
    for (I, J), f in F.blocks.items():
        for K, g in gidx.get(J, ()):
            h = compose(g, f)
            if (I, K) in R:
                R[(I, K)].add_into(h)
            else:
                R[(I, K)] = h
    return BMor(F.X, F.a, G.b, R)


def btensor(F, G):
    R = {}
    for (I, J), f in F.blocks.items():
        for (I2, J2), g in G.blocks.items():
            h = tensor(f, g)
            key = (I + I2, J + J2)
            if key in R:
                R[key].add_into(h)
            else:
                R[key] = h
    return BMor(F.X, F.a + G.a, F.b + G.b, R)


def bidentity(X, a):
    R = {}
    for I in itertools.product(range(len(X.summands)), repeat=a):
        R[(I, I)] = identity(tensor_words([X.summands[i] for i in I]))
    return BMor(X, a, a, R)


def bswap(X):
    R = {}
    n = len(X.summands)
    for i in range(n):
        for j in range(n):
            wi, wj = X.summands[i], X.summands[j]
            perm = [len(wj) + k for k in range(len(wi))] + [k for k in range(len(wj))]
            R[((i, j), (j, i))] = perm_mor(wi + wj, perm)
    return BMor(X, 2, 2, R)


def unit_bmor(X):
    return BMor(X, 0, 0, {((), ()): identity(())})


def equations(F):
    eqs = []
    for (I, J), f in F.blocks.items():
        for p, c in f.terms.items():
            if c:
                eqs.append(c)
    return eqs

# ------------------------------------------------------------------ self-tests


def _rand_mor(src, tgt, rng, density=0.5):
    R = {}
    for o in orbit_basis(src, tgt):
        if rng.random() < density:
            c = rng.randint(-3, 3)
            if c:
                R[o] = pconst(c)
    return Mor(src, tgt, R)


def _eq(f, g):
    h = f.copy().add_into(g, -1)
    return h.is_zero()


def selftest(verbose=True):
    import random
    rng = random.Random(29)
    log = []

    def ok(name, cond):
        log.append((name, bool(cond)))
        if verbose:
            print(("PASS " if cond else "FAIL ") + name)
        return cond
    R1 = (1,)
    one = ()
    # End(C(R)): orbits x<y, x=y, x>y
    Elt = single(R1, R1, ((('s', 0),), (('t', 0),)))   # s < t
    Eeq = single(R1, R1, ((('s', 0), ('t', 0)),))
    Egt = single(R1, R1, ((('t', 0),), (('s', 0),)))
    ok("identity of C(R) is the diagonal orbit", _eq(identity(R1), Eeq))
    # (E_<)^2 = -E_<  ;  E_< E_> = -(E_< + E_= + E_>)
    ok("E_<^2 = -E_<", _eq(compose(Elt, Elt), Elt.scale(pconst(-1))))
    ok("E_>^2 = -E_>", _eq(compose(Egt, Egt), Egt.scale(pconst(-1))))
    tot = Elt.copy().add_into(Eeq).add_into(Egt)
    ok("E_< E_> = -(sum of all orbits)", _eq(compose(Egt, Elt), tot.scale(pconst(-1))))
    ok("E_> E_< = -(sum of all orbits)", _eq(compose(Elt, Egt), tot.scale(pconst(-1))))
    # rigidity: ev, coev on C(R); zigzag
    ev = single((1, 1), one, ((('s', 0), ('s', 1)),))
    coev = single(one, (1, 1), ((('t', 0), ('t', 1)),))
    z1 = compose(tensor(ev, identity(R1)), tensor(identity(R1), coev))
    ok("zigzag (ev x id)(id x coev) = id", _eq(z1, identity(R1)))
    z2 = compose(tensor(identity(R1), ev), tensor(coev, identity(R1)))
    ok("zigzag (id x ev)(coev x id) = id", _eq(z2, identity(R1)))
    dimR = compose(ev, compose(perm_mor((1, 1), [1, 0]), coev))
    ok("dim C(R) = -1", dimR.terms == {(): {(): -1}})
    # dim C(R^2) = 1 via ev/coev of C(R)^{x2}
    # trace of idempotents: e1 = projection to 1, e2, e3 = L_bullet, L_circ
    a = Elt.scale(pconst(-1))
    b = Egt.scale(pconst(-1))

    def tr(f):
        # tr f = ev o c o (f x id) o coev
        return compose(ev, compose(perm_mor((1, 1), [1, 0]), compose(tensor(f, identity(R1)), coev))).terms.get((), {}).get((), 0)
    e1 = compose(b, a)
    e2 = identity(R1).add_into(b, -1)
    e3 = identity(R1).add_into(a, -1)
    ok("e1 = ab idempotent", _eq(compose(e1, e1), e1))
    ok("e2 idempotent", _eq(compose(e2, e2), e2))
    ok("e3 idempotent", _eq(compose(e3, e3), e3))
    ok("e1 e2 = 0 = e2 e3 = e1 e3", compose(e1, e2).is_zero() and compose(e2, e3).is_zero() and compose(e1, e3).is_zero())
    ok("traces (1,-1,-1)", (tr(e1), tr(e2), tr(e3)) == (1, -1, -1))
    # associativity of composition and interchange law, random
    words = [(1,), (1, 1), (0, 1), (1, 0, 1), ()]
    good = True
    for trial in range(40):
        A, B, C, D = [rng.choice(words) for _ in range(4)]
        if sum(A) + sum(B) + sum(C) + sum(D) > 6:
            continue
        f, g, h = _rand_mor(A, B, rng), _rand_mor(B, C, rng), _rand_mor(C, D, rng)
        if not _eq(compose(h, compose(g, f)), compose(compose(h, g), f)):
            good = False
            break
    ok("associativity of composition (random)", good)
    good = True
    for trial in range(30):
        A, B, C = [rng.choice(words[:4]) for _ in range(3)]
        A2, B2, C2 = [rng.choice(words[:3]) for _ in range(3)]
        if sum(A) + sum(B) + sum(C) + sum(A2) + sum(B2) + sum(C2) > 7:
            continue
        f1, g1 = _rand_mor(A, B, rng), _rand_mor(B, C, rng)
        f2, g2 = _rand_mor(A2, B2, rng), _rand_mor(B2, C2, rng)
        lhs = compose(tensor(g1, g2), tensor(f1, f2))
        rhs = tensor(compose(g1, f1), compose(g2, f2))
        if not _eq(lhs, rhs):
            good = False
            break
    ok("interchange law (random)", good)
    good = True
    for trial in range(20):
        A, B = rng.choice(words[:4]), rng.choice(words[:4])
        A2, B2 = rng.choice(words[:3]), rng.choice(words[:3])
        if sum(A) + sum(B) + sum(A2) + sum(B2) > 7:
            continue
        f, g = _rand_mor(A, B, rng), _rand_mor(A2, B2, rng)
        cA = perm_mor(A + A2, [len(A2) + k for k in range(len(A))] + list(range(len(A2))))
        cB = perm_mor(B + B2, [len(B2) + k for k in range(len(B))] + list(range(len(B2))))
        if not _eq(compose(cB, tensor(f, g)), compose(tensor(g, f), cA)):
            good = False
            break
    ok("naturality of the symmetry (random)", good)
    # pointwise multiplication on C(R) (restriction to the diagonal) is assoc, comm, with unit const 1
    m = single((1, 1), R1, ((('s', 0), ('s', 1), ('t', 0)),))
    u = single(one, R1, ((('t', 0),),))
    ok("C(R) pointwise: associative", _eq(compose(m, tensor(m, identity(R1))), compose(m, tensor(identity(R1), m))))
    ok("C(R) pointwise: commutative", _eq(compose(m, perm_mor((1, 1), [1, 0])), m))
    ok("C(R) pointwise: unit", _eq(compose(m, tensor(u, identity(R1))), identity(R1)))
    # Frobenius form int: C(R) -> 1 ; pairing int o m = ev ; nondegenerate (ev is)
    integ = single(R1, one, ((('s', 0),),))
    ok("int o m = ev", _eq(compose(integ, m), ev))
    # Hom dimension count D(1,1)=3, D(2,1) orbits on R^3 = 13
    ok("13 orbits on R^3", len(orbit_basis((1, 1), (1,))) == 13)
    # L_bullet x L_bullet = 2 L_{bb} + L_b : check dim Hom(L_b (x) L_b, L_b) = 1 and Hom(L_b(x)L_b, 1) = 0
    # via traces of e (x) e composed with projections
    E = tensor(e2, e2)

    def hom_dim(P, Q, src, tgt):
        """dim of {Q o x o P : x in Hom(src,tgt)} computed by rank over Q."""
        from fractions import Fraction
        rows = []
        keys = {}
        for o in orbit_basis(src, tgt):
            y = compose(Q, compose(single(src, tgt, o), P))
            vec = {}
            for k, v in y.terms.items():
                c = v.get((), 0)
                if c:
                    if k not in keys:
                        keys[k] = len(keys)
                    vec[keys[k]] = Fraction(c)
            rows.append(vec)
        # rank
        rank = 0
        pivots = {}
        for r in rows:
            r = dict(r)
            while r:
                col = min(r.keys())
                if col in pivots:
                    pr = pivots[col]
                    f = r[col] / pr[col]
                    for kk, vv in pr.items():
                        nv = r.get(kk, 0) - f * vv
                        if nv:
                            r[kk] = nv
                        elif kk in r:
                            del r[kk]
                else:
                    pivots[col] = r
                    rank += 1
                    break
        return rank
    ok("dim Hom(Lb (x) Lb, Lb) = 1", hom_dim(E, e2, (1, 1), (1,)) == 1)
    ok("dim Hom(Lb (x) Lb, 1) = 0", hom_dim(E, e1, (1, 1), (1,)) == 0)
    ok("dim Hom(Lb (x) Lb, Lc) = 0", hom_dim(E, e3, (1, 1), (1,)) == 0)
    ok("dim End(Lb (x) Lb) = 2^2+1 = 5", hom_dim(E, E, (1, 1), (1, 1)) == 5)
    Ebc = tensor(e2, e3)
    ok("dim End(Lb (x) Lc) = 5 (five distinct simples)", hom_dim(Ebc, Ebc, (1, 1), (1, 1)) == 5)
    ok("dim Hom(Lb (x) Lc, 1) = 1", hom_dim(Ebc, e1, (1, 1), (1,)) == 1)
    nfail = sum(1 for _, c in log if not c)
    print(f"self-test: {len(log) - nfail}/{len(log)} passed")
    return nfail == 0


if __name__ == '__main__':
    if '--test' in sys.argv:
        sys.exit(0 if selftest() else 1)
