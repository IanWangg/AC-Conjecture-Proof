#!/usr/bin/env python3
"""Round 29 (dimzero): unimodular cocommutative Hopf structures on small objects of the Delannoy category.

Writes a Singular script imposing ALL axioms of a unimodular cocommutative Hopf algebra (Bobtcheva Def. 3.5):
associativity, unit, coassociativity, counit, bialgebra, eps.mu = eps(x)eps, Delta.eta = eta(x)eta,
eps.eta = 1, both antipode identities, cocommutativity, two-sided integral element Lambda, two-sided
integral form lam, lam.Lambda = 1, on an object X = sum of words (see round29_dimzero_delannoy.py).

Gauge fixing (option 'pt0', the default when summand 0 is the unit word ()): by an automorphism of X we may
assume eta = inclusion of summand 0 and eps = projection onto summand 0 (proof in the report, Lemma 2.1).
Then the unit/counit axioms, eps.mu = eps(x)eps, eps.S = eps and S.eta = eta force
   mu(1 (x) h) = h = mu(h (x) 1),  mu(Hbar (x) Hbar) in Hbar,  Delta(h) = h(x)1 + 1(x)h + Dbar(h),
   S = id on summand 0, S(Hbar) in Hbar,
with Hbar = sum of the summands 1, 2, ...  Only mubar, Dbar, Sbar, Lambda, lam are unknown.
Option 'none': every structure map is unknown (used for objects without a unit summand).

Usage: python3 -B round29_dimzero_hopfsys.py OBJ OUT.sing [chars]   chars e.g. 0,2,3,5 (default 0,2,3,5,7)
   OBJ: 1R   = 1 + C(R)            (= 1+1+L_b+L_c, dim 0)
        R    = C(R)                (dim -1; gauge eta = const function, eps = -integral)
        11R  = 1 + 1 + C(R)        (dim 1)
        1RR  = 1 + C(R) + C(R)     (dim -1)
        11   = 1 + 1 (control: k[Z/2] and, in char 2, also the dual of k[Z/2])
        1    = 1 (control)
"""
import sys
import itertools
sys.path.insert(0, __file__.rsplit('/', 1)[0] if '/' in __file__ else '.')
from round29_dimzero_delannoy import (Obj, BMor, Mor, bcompose, btensor, bidentity, bswap, unit_bmor,
                                      equations, orbit_basis, tensor_words, identity, pvar, pconst, single)

OBJS = {
    '1R': [(), (1,)],
    'R': [(1,)],
    '11R': [(), (), (1,)],
    '1RR': [(), (1,), (1,)],
    '11': [(), ()],
    '1': [()],
}


def unknown_block(X, I, J, prefix, names):
    src = tensor_words([X.summands[i] for i in I])
    tgt = tensor_words([X.summands[j] for j in J])
    terms = {}
    for o in orbit_basis(src, tgt):
        idx = len(names)
        names.append(f"{prefix}{idx}")
        terms[o] = pvar(idx)
    return Mor(src, tgt, terms)


def unknown_bmor(X, a, b, prefix, names, allowed=None):
    R = {}
    n = len(X.summands)
    for I in itertools.product(range(n), repeat=a):
        for J in itertools.product(range(n), repeat=b):
            if allowed is not None and not allowed(I, J):
                continue
            R[(I, J)] = unknown_block(X, I, J, prefix, names)
    return BMor(X, a, b, R)


def id_block(X, i):
    return identity(X.summands[i])


def build(objname, gauge):
    X = Obj(OBJS[objname], objname)
    n = len(X.summands)
    names = []
    if gauge == 'pt0':
        assert X.summands[0] == ()
        bar = list(range(1, n))
        # mu
        mu = BMor(X, 2, 1, {})
        mu.blocks[((0, 0), (0,))] = identity(())
        for w in bar:
            mu.blocks[((0, w), (w,))] = id_block(X, w)
            mu.blocks[((w, 0), (w,))] = id_block(X, w)
        mub = unknown_bmor(X, 2, 1, 'm', names, allowed=lambda I, J: I[0] != 0 and I[1] != 0 and J[0] != 0)
        mu.blocks.update(mub.blocks)
        eta = BMor(X, 0, 1, {((), (0,)): identity(())})
        De = BMor(X, 1, 2, {})
        De.blocks[((0,), (0, 0))] = identity(())
        for w in bar:
            De.blocks[((w,), (0, w))] = id_block(X, w)
            De.blocks[((w,), (w, 0))] = id_block(X, w)
        Deb = unknown_bmor(X, 1, 2, 'd', names, allowed=lambda I, J: I[0] != 0 and J[0] != 0 and J[1] != 0)
        De.blocks.update(Deb.blocks)
        ep = BMor(X, 1, 0, {((0,), ()): identity(())})
        S = BMor(X, 1, 1, {((0,), (0,)): identity(())})
        Sb = unknown_bmor(X, 1, 1, 's', names, allowed=lambda I, J: I[0] != 0 and J[0] != 0)
        S.blocks.update(Sb.blocks)
    elif gauge == 'constR':
        # X = C(R): eta = constant function (orbit with one target point), eps = -integral
        assert X.summands == [(1,)]
        eta = BMor(X, 0, 1, {((), (0,)): single((), (1,), ((('t', 0),),))})
        ep = BMor(X, 1, 0, {((0,), ()): single((1,), (), ((('s', 0),),), -1)})
        mu = unknown_bmor(X, 2, 1, 'm', names)
        De = unknown_bmor(X, 1, 2, 'd', names)
        S = unknown_bmor(X, 1, 1, 's', names)
    else:
        mu = unknown_bmor(X, 2, 1, 'm', names)
        eta = unknown_bmor(X, 0, 1, 'u', names)
        De = unknown_bmor(X, 1, 2, 'd', names)
        ep = unknown_bmor(X, 1, 0, 'e', names)
        S = unknown_bmor(X, 1, 1, 's', names)
    Lam = unknown_bmor(X, 0, 1, 'L', names)
    lam = unknown_bmor(X, 1, 0, 'l', names)
    return X, names, dict(mu=mu, eta=eta, De=De, ep=ep, S=S, Lam=Lam, lam=lam)


def axiom_list(X, M):
    mu, eta, De, ep, S, Lam, lam = (M[k] for k in ('mu', 'eta', 'De', 'ep', 'S', 'Lam', 'lam'))
    id1, id2 = bidentity(X, 1), bidentity(X, 2)
    sw = bswap(X)
    one = unit_bmor(X)
    A = []
    A.append(('assoc', bcompose(mu, btensor(mu, id1)) - bcompose(mu, btensor(id1, mu))))
    A.append(('unitL', bcompose(mu, btensor(eta, id1)) - id1))
    A.append(('unitR', bcompose(mu, btensor(id1, eta)) - id1))
    A.append(('coassoc', bcompose(btensor(De, id1), De) - bcompose(btensor(id1, De), De)))
    A.append(('counitL', bcompose(btensor(ep, id1), De) - id1))
    A.append(('counitR', bcompose(btensor(id1, ep), De) - id1))
    mid = btensor(btensor(id1, sw), id1)
    A.append(('bialg', bcompose(De, mu) - bcompose(btensor(mu, mu), bcompose(mid, btensor(De, De)))))
    A.append(('eps_mu', bcompose(ep, mu) - btensor(ep, ep)))
    A.append(('De_eta', bcompose(De, eta) - btensor(eta, eta)))
    A.append(('eps_eta', bcompose(ep, eta) - one))
    A.append(('antipodeL', bcompose(mu, bcompose(btensor(S, id1), De)) - bcompose(eta, ep)))
    A.append(('antipodeR', bcompose(mu, bcompose(btensor(id1, S), De)) - bcompose(eta, ep)))
    A.append(('cocomm', bcompose(sw, De) - De))
    A.append(('LamL', bcompose(mu, btensor(Lam, id1)) - bcompose(Lam, ep)))
    A.append(('LamR', bcompose(mu, btensor(id1, Lam)) - bcompose(Lam, ep)))
    A.append(('lamL', bcompose(btensor(id1, lam), De) - bcompose(eta, lam)))
    A.append(('lamR', bcompose(btensor(lam, id1), De) - bcompose(eta, lam)))
    A.append(('lamLam', bcompose(lam, Lam) - one))
    return A


def poly_str(P, names):
    out = []
    for mono, c in sorted(P.items()):
        fac = [str(c)] + [names[i] for i in mono]
        out.append("*".join(fac))
    s = "+".join(out).replace("+-", "-")
    return s if out else "0"


def main():
    objname, outfile = sys.argv[1], sys.argv[2]
    chars = [int(c) for c in (sys.argv[3] if len(sys.argv) > 3 else '0,2,3,5,7').split(',')]
    gauge = 'pt0' if OBJS[objname][0] == () else ('constR' if objname == 'R' else 'none')
    X, names, M = build(objname, gauge)
    E, tags = [], []
    for name, F in axiom_list(X, M):
        eq = equations(F)
        E.extend(eq)
        tags.append((name, len(eq)))
    seen, uniq = set(), []
    for P in E:
        key = tuple(sorted(P.items()))
        if P and key not in seen:
            seen.add(key)
            uniq.append(P)
    # constant nonzero equation => inconsistent immediately
    with open(outfile, 'w') as fh:
        fh.write(f"// Delannoy object {objname} = {X.summands}; gauge {gauge}; {len(names)} unknowns, {len(uniq)} distinct equations\n")
        fh.write("// " + ", ".join(f"{n}:{c}" for n, c in tags) + "\n")
        fh.write('option(redSB);\n')
        for p in chars:
            tag = f"c{p}"
            fh.write(f"ring r{tag} = {p},({','.join(names)}),dp;\n")
            fh.write("ideal I = " + ",\n  ".join(poly_str(P, names) for P in uniq) + ";\n")
            fh.write("ideal G = std(I);\n")
            fh.write(f'print("CHAR {p}: GB_IS_ONE"); print((size(G)==1) && (deg(G[1])==0));\n')
            fh.write('if (!((size(G)==1) && (deg(G[1])==0))) { print("dim"); print(dim(G)); '
                     'if (dim(G)==0) { print("vdim"); print(vdim(G)); } print("GB size"); print(size(G)); '
                     'if (size(G) < 80) { print(G); } }\n')
        fh.write("quit;\n")
    print(f"{objname}: {len(names)} unknowns ({', '.join(sorted(set(n[0] for n in names)))}), "
          f"{len(uniq)} distinct equations; tags {tags}")


if __name__ == '__main__':
    main()
