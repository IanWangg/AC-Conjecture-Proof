#!/usr/bin/env python3
"""Round 25 kingtv: fully independent re-check of one weight-specialised CRT component.

Independent of round25_kingtv_core.py AND of Singular: the ideal generators and state sums come
from the second implementation (round25_kingtv_second.py), the Groebner basis and the reductions
from sympy (over GF(p)).  Checks, in the component t = eps, w = c:
    TV(Y7) - TV(B^3 spine) reduces to 0, and TV(Q) - TV(B^3) for a Z/2-control Q does not.

  python3 round25_kingtv_sympycheck.py <colourset> <signs> <weights> [--char p]
e.g. python3 round25_kingtv_sympycheck.py inv3 -- -+ 1,2
"""
import argparse
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sympy
from round25_kingtv_second import colourset, Canon, Spine, ideal_generators
from round25_kingtv_data import FM_Y7


def load_codes():
    with open(os.path.join(HERE, '..', 'results', 'round25_kingtv_small_polyhedra.json')) as fh:
        small = json.load(fh)
    with open(os.path.join(HERE, '..', 'results', 'round25_kingtv_torsion_polyhedra.json')) as fh:
        tors = json.load(fh)
    z2 = [e for e in tors if e['H1_torsion'] == [2] and e['n_twisted'] == 0][0]
    z3 = [e for e in tors if e['H1_torsion'] == [3] and e['n_twisted'] == 0][0]
    return {"Y7": FM_Y7, "B3 (small2)": small[2]["matveev"], "B3' (small9)": small[9]["matveev"],
            "Z/2 control": z2["matveev"], "Z/3 control": z3["matveev"]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('colourset')
    ap.add_argument('signs')
    ap.add_argument('weights')
    ap.add_argument('--char', type=int, default=32003)
    ap.add_argument('--method', default='buchberger', choices=['buchberger', 'f5b'])
    a = ap.parse_args()
    labels, inv = colourset(a.colourset)
    C = Canon(labels, inv)
    orbit_reps = []
    for x in labels:
        if C.wname(x) not in [C.wname(y) for y in orbit_reps]:
            orbit_reps.append(x)
    orbit_reps.sort(key=lambda x: int(C.wname(x)[1:]))
    vals = {}
    for x, sg, w in zip(orbit_reps, a.signs, a.weights.split(',')):
        vals[C.tname(x)] = 1 if sg == '+' else -1
        vals[C.wname(x)] = int(w)
    p = a.char

    def specialise(P):
        out = {}
        for m, c in P.items():
            coeff = c
            rest = []
            for v, e in m:
                if v in vals:
                    coeff *= vals[v] ** e
                else:
                    rest.append((v, e))
            key = tuple(rest)
            out[key] = out.get(key, 0) + coeff
        return {m: c for m, c in out.items() if c % p != 0}

    t0 = time.time()
    gens = [specialise(P) for P in ideal_generators(labels, inv, C)]
    gens = [g for g in gens if g]
    varnames = sorted({v for g in gens for m in g for v, _ in m})
    syms = sympy.symbols(varnames)
    idx = {v: i for i, v in enumerate(varnames)}

    def to_poly(P):
        terms = {}
        for m, c in P.items():
            exps = [0] * len(varnames)
            for v, e in m:
                exps[idx[v]] += e
            assert c.denominator == 1
            terms[tuple(exps)] = int(c.numerator) % p
        return sympy.Poly.from_dict(terms, *syms, modulus=p)

    polys = []
    seen = set()
    for g in gens:
        P = to_poly(g)
        if P.is_zero:
            continue
        P = P.monic()
        key = tuple(sorted(P.as_dict().items()))
        if key not in seen:
            seen.add(key)
            polys.append(P)
    print("%s signs %s weights %s over GF(%d): %d variables, %d distinct specialised generators (%.1f s)" % (
        a.colourset, a.signs, a.weights, p, len(varnames), len(polys), time.time() - t0), flush=True)
    G = sympy.groebner([P.as_expr() for P in polys], *syms, modulus=p, order='grevlex', method=a.method)
    print("sympy Groebner basis: %d elements (%.1f s)" % (len(G.exprs), time.time() - t0), flush=True)
    codes = load_codes()
    tv = {}
    for nm, code in codes.items():
        S = specialise(Spine(code).state_sum(labels, inv, C))
        for m in S:
            for v, _ in m:
                assert v in idx, "state sum variable %s not in the ideal's ring" % v
        tv[nm] = to_poly(S) if S else sympy.Poly(0, *syms, modulus=p)
    ref = tv["B3 (small2)"]
    for nm in codes:
        if nm == "B3 (small2)":
            continue
        d = (tv[nm] - ref).as_expr()
        _, r = G.reduce(d)
        print("TV(%s) - TV(B3) reduces to %s" % (nm, "0" if r == 0 else "a NONZERO remainder (%d terms)" % len(sympy.Add.make_args(r))))
    _, r = G.reduce(ref.as_expr())
    print("TV(B3) itself reduces to %s" % (r if r != 0 else "0"))


if __name__ == '__main__':
    main()
