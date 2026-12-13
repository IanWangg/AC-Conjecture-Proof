#!/usr/bin/env python3
"""Round 33 `stable`: King's equations on the support of a fusion ring (as Round 32's
round32_stable_ngchart.py: Round 25 templates U, T1, Lt and T, w = a dimension function mod p, t_i^2 = 1),
written once to a JSON cache, then turned into Singular scripts with different handling of the strict unit:

  --unit single   one Rabinowitsch generator u*prod(theta classes)-1   (Round 32's choice; degree 1 + #theta)
  --unit each     one inverse variable per theta class: u_k*V_k - 1     (degree 2 each)
  --unit none     no condition; the script then saturates by each theta variable in turn (sat), which removes
                  exactly the components on which some theta class vanishes
and with the t-signs free or fixed (--tfix +,-,+,+), and optionally in two stages (--staged: Groebner basis of
U, T1, Lt first, then the T equations added to it).

  python3 -B round33_stable_chart.py gen  --m 5 --p 5 --dims 1,1,4,4,1 --triads ... CACHE.json
  python3 -B round33_stable_chart.py sing CACHE.json OUT.sing [--unit none] [--tfix +,+,-,-] [--staged] [--char0]

--char0: for integer dims of absolute value 1 (e.g. the character (1,1,-1,-1,1)), generate the cache with a large
prime (2147483647, dims reduced mod p) and lift the coefficients to Z (symmetric residues); the script then works
over Q.
"""
import argparse
import itertools
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


def gen(a):
    from round25_statesum_core import Labels, PAIRS
    from round25_statesum_equations import (lhs_vertex, rhs_U, rhs_T1, rhs_Lt, lhs_T, rhs_T)
    m, p = a.m, a.p

    def md(x):
        return x % p
    dims = [md(int(x)) for x in a.dims.split(",")]
    adm = set(tuple(sorted(int(c) for c in t)) for t in a.triads.split(","))
    for x in range(m):
        adm.add(tuple(sorted((0, x, x))))
    lab = Labels(m)

    def node_triads(col):
        out = []
        for x in range(4):
            out.append(tuple(sorted(col[k] for k, (u, v) in enumerate(PAIRS) if x in (u, v))))
        return out
    sup = [k for k, col in enumerate(lab.orbits) if all(t in adm for t in node_triads(col))]
    supset = set(sup)
    theta = [k for k in sup if 0 in lab.orbits[k]]
    vname = {k: "V" + "".join(map(str, lab.orbits[k])) for k in sup}

    def val(v):
        if v < lab.offW:
            return ("var", vname[v]) if v in supset else ("zero",)
        if v < lab.offT:
            return ("num", dims[v - lab.offW])
        i = v - lab.offT
        return ("num", 1) if i == 0 else ("var", "t%d" % i)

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

    def norm(P):
        Q = {}
        for mono, c in P.items():
            cnt = {}
            for x in mono:
                cnt[x] = cnt.get(x, 0) + 1
            lst = []
            for x, e in sorted(cnt.items()):
                if x.startswith("t"):
                    e %= 2
                lst += [x] * e
            key = tuple(lst)
            Q[key] = md(Q.get(key, 0) + c)
        Q = {k: v for k, v in Q.items() if v}
        if not Q:
            return None
        return "+".join("(%d)%s" % (c, "".join("*" + x for x in mono)) for mono, c in sorted(Q.items()))
    loc = set()
    for col in itertools.product(range(m), repeat=6):
        L = poly(lhs_vertex(lab, *col))
        for fn in (rhs_U, rhs_T1, rhs_Lt):
            s = norm(sub(L, poly(fn(lab, *col))))
            if s:
                loc.add(s)
    teq = set()
    for j in itertools.product(range(m), repeat=3):
        if tuple(sorted(j)) not in adm:
            continue
        for cuv in itertools.product(range(m), repeat=3):
            for cwv in itertools.product(range(m), repeat=3):
                cu = {(0, 1): cuv[0], (0, 2): cuv[1], (1, 2): cuv[2]}
                cw = {(0, 1): cwv[0], (0, 2): cwv[1], (1, 2): cwv[2]}
                s = norm(sub(poly(lhs_T(lab, j, cu, cw)), poly(rhs_T(lab, j, cu, cw))))
                if s:
                    teq.add(s)
    bub = {}
    for tau in sorted(adm):
        P = {}
        for x, y, z in itertools.product(range(m), repeat=3):
            k = lab.V((tau[0], tau[1], tau[2], x, y, z))
            if k not in supset:
                continue
            c = md(dims[x] * dims[y] * dims[z])
            P[vname[k]] = md(P.get(vname[k], 0) + c)
        bub["".join(map(str, tau))] = "+".join("(%d)*%s^2" % (c, v) for v, c in sorted(P.items()) if c) or "0"
    rec = dict(m=m, p=p, dims=dims, triads=a.triads, vars=[vname[k] for k in sup], theta=[vname[k] for k in theta],
               loc=sorted(loc - teq), teq=sorted(teq), bub=bub)
    json.dump(rec, open(a.out, "w"))
    print("m=%d p=%d classes %d theta %d local eqs %d T eqs %d" % (m, p, len(sup), len(theta), len(rec["loc"]),
                                                                 len(rec["teq"])))


def sing(a):
    rec = json.load(open(a.cache))
    m, p = rec["m"], rec["p"]
    V = rec["vars"]
    theta = rec["theta"]
    tv = ["t%d" % i for i in range(1, m)]
    loc, teq = rec["loc"], rec["teq"]
    if a.char0:
        # characteristic 0 from a cache generated with a large prime p: every coefficient is a small integer
        # (template coefficients times products of dims, all of absolute value < p/2 when the dims are +-1),
        # so the symmetric residue is the integer itself
        import re

        def lift(x):
            return re.sub(r"\((\d+)\)", lambda mm: "(%d)" % (int(mm.group(1)) - p if int(mm.group(1)) > p // 2
                                                               else int(mm.group(1))), x)
        assert p > 10 ** 6, "--char0 needs a cache generated with a large prime"
        loc = [lift(x) for x in loc]
        teq = [lift(x) for x in teq]
        rec["bub"] = {k: lift(v) for k, v in rec["bub"].items()}
    if a.tfix:
        sg = [1 if s == "+" else -1 for s in a.tfix.split(",")]
        def fix(s):
            for i in range(m - 1, 0, -1):
                s = s.replace("*t%d" % i, "*(%d)" % sg[i - 1])
            return s
        loc = sorted(set(fix(s) for s in loc))
        teq = sorted(set(fix(s) for s in teq))
        tv = []
    uv = []
    extra = ["%s^2-1" % t for t in tv]
    if a.fix:
        # gauge fixing, e.g. V000111=1: the triad sign gauge g(0,a,a) = -1 flips the sign of V000aaa (node triads
        # (0,0,0) and three times (0,a,a)) and of no other V000bbb, so one root may be chosen for each label a
        for kv in a.fix.split(","):
            k, v = kv.split("=")
            extra.append("%s-(%s)" % (k, v))
    if a.unit == "single":
        uv = ["u"]
        extra.append("u*" + "*".join(theta) + "-1")
    elif a.unit == "each":
        uv = ["u%d" % k for k in range(len(theta))]
        extra += ["u%d*%s-1" % (k, th) for k, th in enumerate(theta)]
    varlist = V + tv + uv
    L = ["option(redSB);", "option(prot);" if a.prot else "", "LIB \"elim.lib\";",
         "ring r = %d, (%s), dp;" % (0 if a.char0 else p, ",".join(varlist)),
         "int t0 = timer;",
         "ideal Iloc = %s;" % ",\n".join(loc + extra),
         "ideal Iteq = %s;" % ",\n".join(teq)]
    if a.staged:
        L += ["ideal G0 = std(Iloc);", 'print("STAGE1 GBSIZE " + string(size(G0)) + " DIM " + string(dim(G0)) + " t=" + string(timer-t0));',
              "ideal G = std(G0 + Iteq);"]
    else:
        L += ["ideal G = std(Iloc + Iteq);"]
    L += ['print("STD done t=" + string(timer-t0) + " GBSIZE " + string(size(G)));']
    if a.unit == "none":
        L += ["int k;", "list SL;"]
        for th in theta:
            L += ["if (G[1] != 1) { SL = sat(G, %s); G = std(SL[1]); }" % th]
        L += ['print("SAT done t=" + string(timer-t0));']
    L += ['if (G[1] == 1) { print("UNIT_IDEAL"); } else {',
          '  print("DIM " + string(dim(G)));',
          '  if (dim(G) == 0) { print("VDIM " + string(vdim(G))); }',
          '  print("GBSIZE " + string(size(G)));']
    if tv:
        L += ['  print("TVALS"); print(reduce(ideal(%s), G));' % ",".join(tv)]
    L += ['  if (size(G) < 400) { print(G); }', '  print("BUBBLES");']
    for tau, s in rec["bub"].items():
        L.append('  print("B%s = " + string(reduce(%s, G)));' % (tau, s))
    L += ['}', 'print("TOTAL t=" + string(timer-t0));', "quit;"]
    open(a.out, "w").write("\n".join(x for x in L if x) + "\n")
    print("vars %d (V %d, t %d, u %d), local %d, T %d" % (len(varlist), len(V), len(tv), len(uv), len(loc), len(teq)))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["gen", "sing"])
    ap.add_argument("cache")
    ap.add_argument("out", nargs="?")
    ap.add_argument("--m", type=int)
    ap.add_argument("--p", type=int)
    ap.add_argument("--dims")
    ap.add_argument("--triads")
    ap.add_argument("--unit", default="none", choices=["single", "each", "none"])
    ap.add_argument("--tfix", default=None)
    ap.add_argument("--staged", action="store_true")
    ap.add_argument("--fix", default=None, help="gauge fixing, e.g. V000111=1,V000222=2")
    ap.add_argument("--prot", action="store_true")
    ap.add_argument("--char0", action="store_true", help="write the system over Q (cache made with a large prime)")
    a = ap.parse_args()
    if a.mode == "gen":
        a.out = a.cache
        gen(a)
    else:
        sing(a)
