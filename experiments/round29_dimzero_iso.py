#!/usr/bin/env python3
"""Round 29 (dimzero): Hopf structures on H = 1 + C(R) = 1 + u + L_b + L_c in ISOTYPIC coordinates.

Hbar = C(R) = u + A + B with idempotents e1 (u = trivial summand), e2 (A = L_bullet), e3 (B = L_circ)
(HSS Example 4.8).  Every component of mubar, Dbar, Sbar is written in a basis of
e_i o Hom o (e_j (x) e_k)  (resp. (e_j (x) e_k) o Hom o e_i, e_j o End o e_i); all these spaces have
dimension 0 or 1 here, so every unknown is a single coordinate c[i,(j,k)] on which the gauge torus
g = a e1 + b e2 + c e3 acts by a character.  Gauge options (case splits) are passed as a list of
"coordinate=1" normalisations and "coordinate=0" restrictions.

Usage: python3 -B round29_dimzero_iso.py OUT.sing [chars] [extra Singular ideal generators ...]
Prints the dictionary of isotypic coordinates.
"""
import sys
import itertools
from fractions import Fraction
sys.path.insert(0, __file__.rsplit('/', 1)[0] if '/' in __file__ else '.')
from round29_dimzero_delannoy import (Obj, BMor, Mor, compose, tensor, identity, single, orbit_basis,
                                      pvar, pconst, pmul, perm_mor, bcompose, btensor, bidentity, bswap,
                                      unit_bmor, equations)
from round29_dimzero_hopfsys import axiom_list, poly_str

R1 = (1,)
Elt = single(R1, R1, ((('s', 0),), (('t', 0),)))
Egt = single(R1, R1, ((('t', 0),), (('s', 0),)))
a_ = Elt.scale(pconst(-1))
b_ = Egt.scale(pconst(-1))
E1 = compose(b_, a_)                      # projection onto u = trivial summand
E2 = identity(R1).add_into(b_, -1)        # onto L_bullet
E3 = identity(R1).add_into(a_, -1)        # onto L_circ
EID = {1: E1, 2: E2, 3: E3}
NAMES = {1: 'u', 2: 'A', 3: 'B'}


def vec(m):
    return {k: v.get((), 0) for k, v in m.terms.items() if v.get((), 0)}


def basis_of_image(maps):
    """maps: list of Mor (numeric).  Return a list of linearly independent ones spanning their span."""
    rows, out = [], []
    piv = {}
    for m in maps:
        v = {k: Fraction(c) for k, c in vec(m).items()}
        r = dict(v)
        while r:
            col = min(r.keys())
            if col in piv:
                pr = piv[col]
                f = r[col] / pr[col]
                for kk, vv in pr.items():
                    nv = r.get(kk, 0) - f * vv
                    if nv:
                        r[kk] = nv
                    elif kk in r:
                        del r[kk]
            else:
                piv[col] = r
                out.append(m)
                break
    return out


def iso_components(src, tgt, kind):
    """kind 'mu': f: (1,1)->(1,), components e_i f (e_j x e_k);  'De': (1,)->(1,1): (e_j x e_k) f e_i;
    'S': (1,)->(1,): e_j f e_i.  Returns list of (label, basis morphism)."""
    comps = []
    for o in orbit_basis(src, tgt):
        pass
    if kind == 'mu':
        for i, j, k in itertools.product((1, 2, 3), repeat=3):
            imgs = [compose(EID[i], compose(single(src, tgt, o), tensor(EID[j], EID[k]))) for o in orbit_basis(src, tgt)]
            for n, bm in enumerate(basis_of_image([m for m in imgs if vec(m)])):
                comps.append((f"m_{NAMES[j]}{NAMES[k]}_{NAMES[i]}{n if n else ''}", bm))
    elif kind == 'De':
        for i, j, k in itertools.product((1, 2, 3), repeat=3):
            imgs = [compose(tensor(EID[j], EID[k]), compose(single(src, tgt, o), EID[i])) for o in orbit_basis(src, tgt)]
            for n, bm in enumerate(basis_of_image([m for m in imgs if vec(m)])):
                comps.append((f"d_{NAMES[i]}_{NAMES[j]}{NAMES[k]}{n if n else ''}", bm))
    elif kind == 'S':
        for i, j in itertools.product((1, 2, 3), repeat=2):
            imgs = [compose(EID[j], compose(single(src, tgt, o), EID[i])) for o in orbit_basis(src, tgt)]
            for n, bm in enumerate(basis_of_image([m for m in imgs if vec(m)])):
                comps.append((f"s_{NAMES[i]}_{NAMES[j]}{n if n else ''}", bm))
    return comps


def build_iso():
    X = Obj([(), (1,)], '1R')
    names = []

    def lincomb(comps, src, tgt):
        terms = {}
        for label, bm in comps:
            idx = len(names)
            names.append(label)
            for k, c in vec(bm).items():
                cur = terms.setdefault(k, {})
                cur[(idx,)] = cur.get((idx,), 0) + c
        return Mor(src, tgt, {k: v for k, v in terms.items() if v})
    mu = BMor(X, 2, 1, {})
    mu.blocks[((0, 0), (0,))] = identity(())
    mu.blocks[((0, 1), (1,))] = identity(R1)
    mu.blocks[((1, 0), (1,))] = identity(R1)
    cm = iso_components((1, 1), (1,), 'mu')
    mu.blocks[((1, 1), (1,))] = lincomb(cm, (1, 1), (1,))
    eta = BMor(X, 0, 1, {((), (0,)): identity(())})
    De = BMor(X, 1, 2, {})
    De.blocks[((0,), (0, 0))] = identity(())
    De.blocks[((1,), (0, 1))] = identity(R1)
    De.blocks[((1,), (1, 0))] = identity(R1)
    cd = iso_components((1,), (1, 1), 'De')
    De.blocks[((1,), (1, 1))] = lincomb(cd, (1,), (1, 1))
    ep = BMor(X, 1, 0, {((0,), ()): identity(())})
    S = BMor(X, 1, 1, {((0,), (0,)): identity(())})
    cs = iso_components((1,), (1,), 'S')
    S.blocks[((1,), (1,))] = lincomb(cs, (1,), (1,))
    # Lambda = L0 eta + L1 * (constant function u0), lam = l0 eps + l1 * integral
    names.extend(['L0', 'L1', 'l0', 'l1'])
    iL0, iL1, il0, il1 = len(names) - 4, len(names) - 3, len(names) - 2, len(names) - 1
    Lam = BMor(X, 0, 1, {((), (0,)): Mor((), (), {(): pvar(iL0)}),
                         ((), (1,)): Mor((), R1, {((('t', 0),),): pvar(iL1)})})
    lam = BMor(X, 1, 0, {((0,), ()): Mor((), (), {(): pvar(il0)}),
                         ((1,), ()): Mor(R1, (), {((('s', 0),),): pvar(il1)})})
    return X, names, dict(mu=mu, eta=eta, De=De, ep=ep, S=S, Lam=Lam, lam=lam)


def main():
    outfile = sys.argv[1]
    chars = [int(c) for c in (sys.argv[2] if len(sys.argv) > 2 else '0').split(',')]
    extra = sys.argv[3:]
    X, names, M = build_iso()
    E = []
    tags = []
    for name, F in axiom_list(X, M):
        eq = equations(F)
        tags.append((name, len(eq)))
        E.extend(eq)
    seen, uniq = set(), []
    for P in E:
        key = tuple(sorted(P.items()))
        if P and key not in seen:
            seen.add(key)
            uniq.append(P)
    print(f"variables ({len(names)}): {names}")
    print(f"{len(uniq)} equations; tags {tags}")
    with open(outfile, 'w') as fh:
        fh.write(f"// 1+C(R) isotypic coordinates; {len(names)} unknowns; {len(uniq)} equations; extra {extra}\n")
        fh.write('LIB "primdec.lib";\noption(redSB);\n')
        for p in chars:
            fh.write(f"ring r{p} = {p},({','.join(names)}),dp;\n")
            fh.write("ideal I = " + ",\n  ".join(poly_str(P, names) for P in uniq) + ";\n")
            if extra:
                fh.write("I = I + ideal(" + ",".join(extra) + ");\n")
            fh.write("ideal G = std(I);\n")
            fh.write(f'print("CHAR {p}: GB_IS_ONE " + string((size(G)==1) && (deg(G[1])==0)));\n')
            fh.write('if (!((size(G)==1) && (deg(G[1])==0))) { print("dim " + string(dim(G))); print(G); }\n')
        fh.write("quit;\n")


if __name__ == '__main__':
    main()
