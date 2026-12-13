#!/usr/bin/env python3
"""Round 28 `charp`: second check of the Rep(G) state-sum data of round28_charp_repg.py (G = S3, S4).

Independent of the template equations: compute Z(P) directly (Round-25 Poly + statesum_num, with
edge weights), modulo a large prime p (all denominators of the data are products of 2, 3, 5), on
the abalone, Bing's house and Y7, and on polyhedra obtained from them by random T, U, T1, L~ moves
(Round-25 move implementations, twistedness recomputed).  Z must be unchanged by every move.
Also: the written-out T template of round28_charp_repg.py is compared with round25 lhs_T/rhs_T on
random colourings, and a negative control (t of one label negated) must be caught.

  python3 -B experiments/round28_charp_repg_eval.py S4 [--moves 12] [--seed 28] [--maxdisks 7]
"""
import argparse
import itertools
import os
import random
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round28_charp_repg import RepGData, canon  # noqa: E402
from round25_statesum_core import Labels, Poly, all_moves, ABALONE, BING, Y7  # noqa: E402
from round25_statesum_equations import statesum_num, lhs_T, rhs_T, eval_terms  # noqa: E402

P_MOD = 1000003


def data_vals(D, p, flip=None):
    m = D.m
    t = list(D.t)
    if flip is not None:
        t[flip] = -t[flip]
    lab = Labels(m, with_E=True)
    Vc = {}
    for col in itertools.product(range(m), repeat=6):
        c = canon(col)
        if c == col:
            Vc[c] = D.tet(col)
    th = {tr: D.theta(*tr) for tr in D.T}

    def red(fr):
        fr = Fraction(fr)
        return fr.numerator % p * pow(fr.denominator % p, p - 2, p) % p
    vals = [0] * lab.nvars
    for k, orb in enumerate(lab.orbits):
        vals[k] = red(Vc[canon(tuple(orb))])
    for i in range(m):
        vals[lab.W(i)] = D.dims[i] % p
        vals[lab.T(i)] = t[i] % p
    for tr in lab.triples:
        vals[lab.E(*tr)] = red(Fraction(D.eps(*tr)) / th[tr]) if tr in th else 0
    return lab, vals


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("group")
    ap.add_argument("--moves", type=int, default=12)
    ap.add_argument("--seed", type=int, default=28)
    ap.add_argument("--maxdisks", type=int, default=7)
    a = ap.parse_args()
    D = RepGData(a.group)
    p = P_MOD
    lab, vals = data_vals(D, p)
    rng = random.Random(a.seed)
    # (1) written-out T versus the round25 templates on random colourings
    from round28_charp_repg import PIDX  # noqa: F401
    m = D.m
    Vfull = {}
    for col in itertools.product(range(m), repeat=6):
        Vfull[col] = vals[lab.V(col)]
    Eval = {tr: vals[lab.E(*tr)] for tr in lab.triples}
    w = [vals[lab.W(i)] for i in range(m)]
    mism = 0
    for _ in range(400):
        j = tuple(rng.randrange(m) for _ in range(3))
        cuv = tuple(rng.randrange(m) for _ in range(3))
        cwv = tuple(rng.randrange(m) for _ in range(3))
        cu = {(0, 1): cuv[0], (0, 2): cuv[1], (1, 2): cuv[2]}
        cw = {(0, 1): cwv[0], (0, 2): cwv[1], (1, 2): cwv[2]}
        l1 = eval_terms(lhs_T(lab, j, cu, cw), vals, p)
        r1 = eval_terms(rhs_T(lab, j, cu, cw), vals, p)
        j0, j1, j2 = j
        u01, u02, u12 = cuv
        w01, w02, w12 = cwv
        l2 = Vfull[(j0, j1, j2, u01, u02, u12)] * Vfull[(j0, j1, j2, w01, w02, w12)] % p * Eval[tuple(sorted(j))] % p
        r2 = 0
        for J in range(m):
            x = w[J] * Vfull[(j0, u01, u02, w01, w02, J)] % p * Vfull[(j1, u12, u01, w12, w01, J)] % p * \
                Vfull[(j2, u02, u12, w02, w12, J)] % p
            x = x * Eval[tuple(sorted((J, u12, w12)))] % p * Eval[tuple(sorted((J, u02, w02)))] % p * \
                Eval[tuple(sorted((J, u01, w01)))] % p
            r2 = (r2 + x) % p
        if (l1, r1) != (l2, r2):
            mism += 1
    print("written-out T form vs round25 lhs_T/rhs_T on 400 random colourings: %d mismatches" % mism)
    # (2) state sums and random move sequences
    named = [("abalone", Poly(ABALONE)), ("Bing", Poly(BING)), ("Y7", Poly(Y7()))]
    for nm, P in named:
        z = statesum_num(P, lab, vals, p)
        print("Z(%s) = %d mod %d  (V=%d, F=%d, chi=%d, twisted=%d)" % (
            nm, z, p, len(P.vertices), len(P.disks), len(P.disks) - len(P.vertices), sum(P.twisted())))
    viol = 0
    tried = 0
    for nm, P0 in named[:2]:
        P = P0
        z0 = statesum_num(P, lab, vals, p)
        for step in range(a.moves):
            mvs = [mv for mv in all_moves(P) if True]
            rng.shuffle(mvs)
            done = False
            for mv in mvs:
                Pn = mv[1]()
                if len(Pn.disks) > a.maxdisks:
                    continue
                zn = statesum_num(Pn, lab, vals, p)
                tried += 1
                if zn != z0:
                    viol += 1
                    print("  VIOLATION %s step %d move %s" % (nm, step, mv[0]))
                P = Pn
                done = True
                print("  %s step %d: %s -> V=%d F=%d tw=%d Z=%d" % (nm, step, mv[0], len(P.vertices), len(P.disks),
                                                                   sum(P.twisted()), zn))
                break
            if not done:
                break
    print("random moves: %d moved polyhedra, %d violations" % (tried, viol))
    # (3) negative control: negate t on the last label; some moved polyhedron must change Z or some
    # template must fail (checked on the U templates, cheap)
    from round25_statesum_equations import lhs_vertex, rhs_U
    for flip in range(m):
        if D.t[flip] == 1 and flip == 0:
            continue
        labF, valsF = data_vals(D, p, flip=flip)
        bad = sum(1 for six in itertools.product(range(m), repeat=6)
                  if eval_terms(lhs_vertex(labF, *six), valsF, p) != eval_terms(rhs_U(labF, *six), valsF, p))
        print("negative control: t(%d) negated -> %d U-template equations violated" % (flip, bad))


if __name__ == "__main__":
    main()
