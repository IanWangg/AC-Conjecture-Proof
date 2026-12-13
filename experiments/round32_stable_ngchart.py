#!/usr/bin/env python3
"""Round 32 `stable`: King's equations on the support of a given multiplicity-free self-dual fusion
ring, with the face weights fixed to a dimension function mod p (from round32_stable_rings.py), the
twist signs t_1..t_{m-1} as unknowns (t_i^2 = 1, t_0 = 1) and the vertex variables of the admissible
classes as unknowns.  The 'theta' classes (some arc coloured by the unit label 0, all node triads
admissible) are inverted by one Rabinowitsch variable, so only solutions in which the unit acts as a
strict unit survive.  The pure-null condition is automatic for w a dimension function of global
dimension 0 (B = sum_x w_x^2 up to a unit on every supported triad, if the solution is a 6j-system);
it is not imposed separately.  Output: a Singular script that prints whether the ideal is the unit
ideal, its dimension and vdim, and (if zero-dimensional and small) the solutions.

  python3 -B round32_stable_ngchart.py --m 5 --p 17 --dims 1,9,1,1,1 --triads 111,112,113,114,234 out.sing
  Singular -q out.sing

Equations: Round 25 templates (round25_statesum_equations): U, T1, Lt (m^6 boundary colourings each)
and T (m^9), exactly the equations used by every earlier round (King's N = U, L~ = Lt, BE = T; T1 is
implied by T and U but kept).
"""
import argparse
import itertools
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round25_statesum_core import Labels, canon6  # noqa: E402
from round25_statesum_equations import (lhs_vertex, rhs_U, rhs_T1, rhs_Lt, lhs_T, rhs_T)  # noqa: E402
from round25_statesum_core import PAIRS  # noqa: E402


def node_triads(col):
    out = []
    for x in range(4):
        tri = []
        for k, (a, b) in enumerate(PAIRS):
            if x in (a, b):
                tri.append(col[k])
        out.append(tuple(sorted(tri)))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--m", type=int, required=True)
    ap.add_argument("--p", type=int, required=True)
    ap.add_argument("--dims", required=True)
    ap.add_argument("--triads", required=True, help="non-unit admissible triads, e.g. 111,112")
    ap.add_argument("--tfix", default=None, help="fix t, e.g. +,-,+ for labels 1..m-1")
    ap.add_argument("--noT", action="store_true")
    ap.add_argument("out")
    a = ap.parse_args()
    m, p = a.m, a.p

    def md(x):
        return x % p if p else x
    dims = [md(int(x)) for x in a.dims.split(",")]
    adm = set()
    for t in a.triads.split(","):
        adm.add(tuple(sorted(int(c) for c in t)))
    for x in range(m):
        adm.add(tuple(sorted((0, x, x))))
    lab = Labels(m)
    # supported classes
    sup = []
    for k, col in enumerate(lab.orbits):
        if all(t in adm for t in node_triads(col)):
            sup.append(k)
    supset = set(sup)
    theta = [k for k in sup if 0 in lab.orbits[k]]
    vname = {k: "V" + "".join(map(str, lab.orbits[k])) for k in sup}
    tfix = None
    if a.tfix:
        tfix = [1] + [1 if s == "+" else -1 for s in a.tfix.split(",")]
        tfix = [md(x) for x in tfix]

    def val(v):
        """returns ('num', n) or ('var', name) or ('zero',)"""
        if v < lab.offW:
            return ("var", vname[v]) if v in supset else ("zero",)
        if v < lab.offT:
            return ("num", dims[v - lab.offW])
        i = v - lab.offT
        if i == 0:
            return ("num", 1)
        if tfix:
            return ("num", tfix[i])
        return ("var", "t%d" % i)

    def poly(terms):
        out = {}
        for coef, vs in terms:
            c = md(coef)
            mono = []
            zero = False
            for v in vs:
                x = val(v)
                if x[0] == "zero":
                    zero = True
                    break
                if x[0] == "num":
                    c = md(c * x[1])
                else:
                    mono.append(x[1])
            if zero or c == 0:
                continue
            key = tuple(sorted(mono))
            out[key] = md(out.get(key, 0) + c)
        return {k: v for k, v in out.items() if v}

    def sub(P1, P2):
        out = dict(P1)
        for k, v in P2.items():
            out[k] = md(out.get(k, 0) - v)
        return {k: v for k, v in out.items() if v}

    gens = set()

    def emit(P):
        if not P:
            return
        # reduce t^2 -> 1 in monomials
        Q = {}
        for mono, c in P.items():
            lst = []
            cnt = {}
            for x in mono:
                cnt[x] = cnt.get(x, 0) + 1
            for x, e in sorted(cnt.items()):
                if x.startswith("t"):
                    e %= 2
                lst += [x] * e
            key = tuple(lst)
            Q[key] = md(Q.get(key, 0) + c)
        Q = {k: v for k, v in Q.items() if v}
        if not Q:
            return
        s = "+".join("(%d)%s" % (c, "".join("*" + x for x in mono)) for mono, c in sorted(Q.items()))
        gens.add(s)
    six = list(itertools.product(range(m), repeat=6))
    for col in six:
        L = poly(lhs_vertex(lab, *col))
        for fn in (rhs_U, rhs_T1, rhs_Lt):
            emit(sub(L, poly(fn(lab, *col))))
    nT = 0
    if not a.noT:
        # T: only boundary data whose u- and w-classes could be supported on some side
        for j in itertools.product(range(m), repeat=3):
            if tuple(sorted(j)) not in adm:
                continue
            for cuv in itertools.product(range(m), repeat=3):
                for cwv in itertools.product(range(m), repeat=3):
                    cu = {(0, 1): cuv[0], (0, 2): cuv[1], (1, 2): cuv[2]}
                    cw = {(0, 1): cwv[0], (0, 2): cwv[1], (1, 2): cwv[2]}
                    P = sub(poly(lhs_T(lab, j, cu, cw)), poly(rhs_T(lab, j, cu, cw)))
                    if P:
                        nT += 1
                        emit(P)
    # bubble weights B(tau) = sum_{x,y,z} w_x w_y w_z V(tau,x,y,z)^2 (Round 26 Lemma 1.2), tau at node 0
    bub = {}
    for tau in sorted(adm):
        P = {}
        for x, y, z in itertools.product(range(m), repeat=3):
            for perm in set(itertools.permutations(tau)):
                pass
            col = (tau[0], tau[1], tau[2], x, y, z)
            k = lab.V(col)
            if k not in supset:
                continue
            c = md(dims[x] * dims[y] * dims[z])
            key = (vname[k], vname[k])
            P[key] = md(P.get(key, 0) + c)
        bub[tau] = "+".join("(%d)*%s*%s" % (c, a1, a2) for (a1, a2), c in sorted(P.items()) if c) or "0"
    tv = [] if tfix else ["t%d" % i for i in range(1, m)]
    varlist = [vname[k] for k in sup] + tv + ["u"]
    lines = ["option(redSB);", "ring r = %d, (%s), dp;" % (p, ",".join(varlist)), "ideal I ="]
    gl = sorted(gens)
    gl += ["%s^2-1" % t for t in tv]
    gl.append("u*" + "*".join(vname[k] for k in theta) + "-1")
    lines.append(",\n".join(gl) + ";")
    lines += ["ideal G = std(I);",
              'print("NGENS " + string(size(I)) + " NVARS " + string(nvars(r)));',
              'if (G[1] == 1) { print("UNIT_IDEAL"); } else {',
              '  print("DIM " + string(dim(G)));',
              '  if (dim(G) == 0) { print("VDIM " + string(vdim(G))); }',
              '  print("GBSIZE " + string(size(G)));',
              '  print("TVALS"); print(reduce(ideal(%s), G));' % (",".join(tv) if tv else "0"),
              '  print(G);',
              '  print("BUBBLES");']
    for tau, s in bub.items():
        lines.append('  print("B%s = " + string(reduce(%s, G)));' % ("".join(map(str, tau)), s))
    lines += ['}', "quit;"]
    open(a.out, "w").write("\n".join(lines) + "\n")
    print("m=%d p=%d supported classes %d (theta %d), generators %d (T equations kept %d), vars %d"
          % (m, p, len(sup), len(theta), len(gl), nT, len(varlist)))


if __name__ == "__main__":
    main()
