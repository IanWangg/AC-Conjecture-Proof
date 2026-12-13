#!/usr/bin/env python3
"""Round 28 (deligne): Hopf-algebra structures on small objects of Deligne's Rep(S_t).

We work in the partition category P(t) (Deligne; Comes-Ostrik), whose Karoubi envelope
is Rep(S_t).  Objects are words in {1, V} (V = [1] the "t-point set", 1 = [0]); a morphism
X_1..X_a -> Y_1..Y_b between such words is a linear combination of "partial partitions":
a set partition of the V-positions of the source and target.  Composition glues the
middle points and multiplies by t^(number of blocks lying entirely in the middle).

For an object X in {V, 1+V} we write down ALL unknown structure maps
    mu, eta, Delta, eps, S, Lambda, lam
in the partition bases, impose every axiom of a unimodular cocommutative Hopf algebra
(Bobtcheva Def. 3.5): associativity, unit, coassociativity, counit, bialgebra,
eps.mu = eps x eps, Delta.eta = eta x eta, eps.eta = 1, both antipode identities,
cocommutativity, two-sided integral element, two-sided integral form, lam.Lambda = 1,
and emit a Singular script that computes
  (a) a Groebner basis over Q(t)   (generic t), and
  (b) the elimination ideal in Q[t] (the t-values admitting a solution).

Usage:  python3 -B round28_deligne_partition.py OBJ OUT.sing [t1,t2,...]
        (with a list of t-values: test consistency at those t instead of eliminating)
        OBJ in {V, 1V} (and the positive controls 1, 11, 111: k, k[Z/2], k[Z/3] exist for all t)
"""
import sys
import itertools
from collections import defaultdict

# ---------------------------------------------------------------- polynomials
# A polynomial is a dict {(mono, tpow): int}, mono = sorted tuple of variable indices.


def padd(P, Q, s=1):
    R = dict(P)
    for k, v in Q.items():
        R[k] = R.get(k, 0) + s * v
        if R[k] == 0:
            del R[k]
    return R


def pmul(P, Q):
    R = defaultdict(int)
    for (m1, t1), c1 in P.items():
        for (m2, t2), c2 in Q.items():
            R[(tuple(sorted(m1 + m2)), t1 + t2)] += c1 * c2
    return {k: v for k, v in R.items() if v != 0}


def pconst(c, tpow=0):
    return {((), tpow): c} if c else {}


def pvar(i):
    return {((i,), 0): 1}


# ---------------------------------------------------------------- objects / morphisms
# An object is a tuple of 0/1 (0 = unit object 1, 1 = V).
# A basis morphism src -> tgt is a canonical set partition of the points
#   ('s', i) for i with src[i] == 1  and  ('t', j) for j with tgt[j] == 1.
# A morphism is a dict {partition: poly}.


def canon(blocks):
    return tuple(sorted(tuple(sorted(b)) for b in blocks if b))


def set_partitions(pts):
    pts = list(pts)
    if not pts:
        yield ()
        return
    first, rest = pts[0], pts[1:]
    for p in set_partitions(rest):
        p = [list(b) for b in p]
        yield canon([[first]] + p)
        for i in range(len(p)):
            q = [list(b) for b in p]
            q[i] = q[i] + [first]
            yield canon(q)


def points(src, tgt):
    return [('s', i) for i, x in enumerate(src) if x] + [('t', j) for j, x in enumerate(tgt) if x]


def basis(src, tgt):
    return sorted(set(set_partitions(points(src, tgt))))


class Mor:
    def __init__(self, src, tgt, terms=None):
        self.src, self.tgt = tuple(src), tuple(tgt)
        self.terms = {} if terms is None else terms

    def __add__(self, other):
        assert self.src == other.src and self.tgt == other.tgt
        R = dict(self.terms)
        for k, v in other.terms.items():
            R[k] = padd(R.get(k, {}), v)
            if not R[k]:
                del R[k]
        return Mor(self.src, self.tgt, R)

    def __sub__(self, other):
        return self + other.scale(pconst(-1))

    def scale(self, P):
        R = {}
        for k, v in self.terms.items():
            w = pmul(v, P)
            if w:
                R[k] = w
        return Mor(self.src, self.tgt, R)


def compose(g, f):
    """g o f, f: A -> B, g: B -> C."""
    assert f.tgt == g.src, (f.tgt, g.src)
    R = {}
    for pf, cf in f.terms.items():
        for pg, cg in g.terms.items():
            # union-find on labelled points: ('s',i) of A, ('m',j) of B, ('t',k) of C
            parent = {}

            def find(x):
                while parent[x] != x:
                    parent[x] = parent[parent[x]]
                    x = parent[x]
                return x

            def union(a, b):
                ra, rb = find(a), find(b)
                if ra != rb:
                    parent[ra] = rb
            for b in pf:
                for x in b:
                    lab = ('s', x[1]) if x[0] == 's' else ('m', x[1])
                    parent.setdefault(lab, lab)
                for x in b[1:]:
                    union(('s', x[1]) if x[0] == 's' else ('m', x[1]),
                          ('s', b[0][1]) if b[0][0] == 's' else ('m', b[0][1]))
            for b in pg:
                for x in b:
                    lab = ('m', x[1]) if x[0] == 's' else ('t', x[1])
                    parent.setdefault(lab, lab)
                for x in b[1:]:
                    union(('m', x[1]) if x[0] == 's' else ('t', x[1]),
                          ('m', b[0][1]) if b[0][0] == 's' else ('t', b[0][1]))
            comps = defaultdict(list)
            for x in parent:
                comps[find(x)].append(x)
            loops = 0
            blocks = []
            for c in comps.values():
                outer = [x for x in c if x[0] != 'm']
                if not outer:
                    loops += 1
                else:
                    blocks.append(outer)
            key = canon(blocks)
            coef = pmul(pmul(cf, cg), pconst(1, loops))
            R[key] = padd(R.get(key, {}), coef)
            if not R[key]:
                del R[key]
    return Mor(f.src, g.tgt, R)


def tensor(f, g):
    a, b = len(f.src), len(f.tgt)
    R = {}
    for pf, cf in f.terms.items():
        for pg, cg in g.terms.items():
            blocks = [list(bl) for bl in pf]
            for bl in pg:
                blocks.append([(x[0], x[1] + (a if x[0] == 's' else b)) for x in bl])
            key = canon(blocks)
            R[key] = padd(R.get(key, {}), pmul(cf, cg))
            if not R[key]:
                del R[key]
    return Mor(f.src + g.src, f.tgt + g.tgt, R)


def identity(obj):
    blocks = [[('s', i), ('t', i)] for i, x in enumerate(obj) if x]
    return Mor(obj, obj, {canon(blocks): pconst(1)})


def perm_mor(obj, perm):
    """Permutation of tensor factors: position i of source goes to position perm[i]."""
    tgt = [None] * len(obj)
    for i, x in enumerate(obj):
        tgt[perm[i]] = x
    blocks = [[('s', i), ('t', perm[i])] for i, x in enumerate(obj) if x]
    return Mor(obj, tuple(tgt), {canon(blocks): pconst(1)})


# ---------------------------------------------------------------- object X = sum of words
# We treat X = direct sum of words w in WORDS (each word a tuple over {0,1}).
# A morphism X^{(x)a} -> X^{(x)b} is a block matrix over choices of summands.

class Sum:
    def __init__(self, summands):
        self.summands = summands  # list of words


def tensor_words(ws):
    out = ()
    for w in ws:
        out = out + w
    return out


class BMor:
    """Block morphism X^{(x)a} -> X^{(x)b}; blocks indexed by tuples of summand indices."""

    def __init__(self, X, a, b, blocks=None):
        self.X, self.a, self.b = X, a, b
        self.blocks = {} if blocks is None else blocks  # (I, J) -> Mor

    def block_src(self, I):
        return tensor_words([self.X.summands[i] for i in I])

    def __add__(self, other):
        R = dict(self.blocks)
        for k, v in other.blocks.items():
            R[k] = R[k] + v if k in R else v
        return BMor(self.X, self.a, self.b, R)

    def __sub__(self, other):
        R = dict(self.blocks)
        for k, v in other.blocks.items():
            R[k] = R[k] - v if k in R else v.scale(pconst(-1))
        return BMor(self.X, self.a, self.b, R)


def bcompose(G, F):
    assert F.b == G.a
    R = {}
    for (I, J), f in F.blocks.items():
        for (J2, K), g in G.blocks.items():
            if J2 != J:
                continue
            h = compose(g, f)
            R[(I, K)] = R[(I, K)] + h if (I, K) in R else h
    return BMor(F.X, F.a, G.b, R)


def btensor(F, G):
    R = {}
    for (I, J), f in F.blocks.items():
        for (I2, J2), g in G.blocks.items():
            R[(I + I2, J + J2)] = tensor(f, g)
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
            obj = wi + wj
            perm = [len(wj) + k for k in range(len(wi))] + [k for k in range(len(wj))]
            R[((i, j), (j, i))] = perm_mor(obj, perm)
    return BMor(X, 2, 2, R)


def unknown_bmor(X, a, b, prefix, varlist):
    """General morphism X^{(x)a} -> X^{(x)b} with fresh unknown coefficients."""
    R = {}
    n = len(X.summands)
    for I in itertools.product(range(n), repeat=a):
        for J in itertools.product(range(n), repeat=b):
            src = tensor_words([X.summands[i] for i in I])
            tgt = tensor_words([X.summands[j] for j in J])
            terms = {}
            for p in basis(src, tgt):
                idx = len(varlist)
                varlist.append(f"{prefix}{idx}")
                terms[p] = pvar(idx)
            R[(I, J)] = Mor(src, tgt, terms)
    return BMor(X, a, b, R)


def unit_bmor(X):
    """The scalar 1 : 1 -> 1 as a block morphism X^0 -> X^0."""
    return BMor(X, 0, 0, {((), ()): identity(())})


def equations(F):
    eqs = []
    for (I, J), f in F.blocks.items():
        for p, c in f.terms.items():
            if c:
                eqs.append(c)
    return eqs


def poly_str(P, names):
    out = []
    for (mono, tp), c in sorted(P.items()):
        fac = [str(c)]
        if tp:
            fac.append(f"t^{tp}")
        for i in mono:
            fac.append(names[i])
        out.append("*".join(fac))
    return "+".join(out).replace("+-", "-") if out else "0"


def main():
    which, outfile = sys.argv[1], sys.argv[2]
    objs = {'V': [(1,)], '1V': [(0,), (1,)],
            '1': [(0,)], '11': [(0,), (0,)], '111': [(0,), (0,), (0,)]}  # last three: positive controls
    if which not in objs:
        raise SystemExit("OBJ must be one of " + ", ".join(objs))
    X = Sum(objs[which])
    names = []
    mu = unknown_bmor(X, 2, 1, 'm', names)
    eta = unknown_bmor(X, 0, 1, 'u', names)
    De = unknown_bmor(X, 1, 2, 'd', names)
    ep = unknown_bmor(X, 1, 0, 'e', names)
    S = unknown_bmor(X, 1, 1, 's', names)
    Lam = unknown_bmor(X, 0, 1, 'L', names)
    lam = unknown_bmor(X, 1, 0, 'l', names)
    id1, id2 = bidentity(X, 1), bidentity(X, 2)
    sw = bswap(X)
    one = unit_bmor(X)
    E = []
    tags = []

    def add(name, F):
        eq = equations(F)
        E.extend(eq)
        tags.append((name, len(eq)))
    add('assoc', bcompose(mu, btensor(mu, id1)) - bcompose(mu, btensor(id1, mu)))
    add('unitL', bcompose(mu, btensor(eta, id1)) - id1)
    add('unitR', bcompose(mu, btensor(id1, eta)) - id1)
    add('coassoc', bcompose(btensor(De, id1), De) - bcompose(btensor(id1, De), De))
    add('counitL', bcompose(btensor(ep, id1), De) - id1)
    add('counitR', bcompose(btensor(id1, ep), De) - id1)
    mid = btensor(btensor(id1, sw), id1)
    add('bialg', bcompose(De, mu) - bcompose(btensor(mu, mu), bcompose(mid, btensor(De, De))))
    add('eps_mu', bcompose(ep, mu) - btensor(ep, ep))
    add('De_eta', bcompose(De, eta) - btensor(eta, eta))
    add('eps_eta', bcompose(ep, eta) - one)
    add('antipodeL', bcompose(mu, bcompose(btensor(S, id1), De)) - bcompose(eta, ep))
    add('antipodeR', bcompose(mu, bcompose(btensor(id1, S), De)) - bcompose(eta, ep))
    add('cocomm', bcompose(sw, De) - De)
    add('LamL', bcompose(mu, btensor(Lam, id1)) - bcompose(Lam, ep))
    add('LamR', bcompose(mu, btensor(id1, Lam)) - bcompose(Lam, ep))
    add('lamL', bcompose(btensor(id1, lam), De) - bcompose(eta, lam))
    add('lamR', bcompose(btensor(lam, id1), De) - bcompose(eta, lam))
    add('lamLam', bcompose(lam, Lam) - one)
    # remove duplicates
    seen = set()
    uniq = []
    for P in E:
        key = tuple(sorted(P.items()))
        if key not in seen and P:
            seen.add(key)
            uniq.append(P)
    with open(outfile, 'w') as fh:
        fh.write(f"// object {which}; {len(names)} unknowns, {len(uniq)} equations\n")
        fh.write("// " + ", ".join(f"{n}:{c}" for n, c in tags) + "\n")
        fh.write('option(redSB);\n')
        # (a) generic t: Groebner basis over Q(t)
        fh.write(f"ring rq = (0,t),({','.join(names)}),dp;\n")
        fh.write("ideal I = " + ",\n  ".join(poly_str(P, names) for P in uniq) + ";\n")
        fh.write("ideal G = std(I);\n")
        fh.write('print("GENERIC_T_GB_SIZE"); print(size(G));\n')
        fh.write('print("GENERIC_T_GB_IS_ONE"); print((size(G)==1) && (deg(G[1])==0));\n')
        fh.write('if (size(G) < 40) { print(G); }\n')
        if len(sys.argv) > 3:
            # (b') specific t-values: is the specialised system consistent over Q?
            for tv in sys.argv[3].split(','):
                tag = tv.replace('/', 'over').replace('-', 'm')
                fh.write(f"ring rs{tag} = 0,({','.join(names)}),dp;\n")
                fh.write("ideal I = " + ",\n  ".join(poly_str(P, names).replace('t^', '(' + tv + ')^') for P in uniq) + ";\n")
                fh.write("ideal G = std(I);\n")
                fh.write(f'print("t={tv}: GB_IS_ONE"); print((size(G)==1) && (deg(G[1])==0)); print("dim"); print(dim(G));\n')
            fh.write("quit;\n")
            print(f"{which}: {len(names)} unknowns, {len(uniq)} distinct equations; tags {tags}")
            return
        # (b) elimination: which t admit solutions
        fh.write(f"ring rt = 0,({','.join(names)},t),dp;\n")
        fh.write("ideal I = " + ",\n  ".join(poly_str(P, names) for P in uniq) + ";\n")
        fh.write("ideal J = eliminate(I, " + "*".join(names) + ");\n")
        fh.write('print("ELIMINATION_IDEAL_IN_t"); print(J);\n')
        fh.write('print("FACTORS"); print(factorize(J[1]));\n')
        fh.write("quit;\n")
    print(f"{which}: {len(names)} unknowns, {len(uniq)} distinct equations; tags {tags}")


if __name__ == '__main__':
    main()
