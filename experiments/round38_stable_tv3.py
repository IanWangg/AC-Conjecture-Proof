#!/usr/bin/env python3
"""Round 38 `stable`: King's three-colour state sum modulo the Biedenharn-Elliott ideal (research/round-38-stable.md,
section 3).

tv~_{3,1} here means the three-colour analogue of the tv~_{2,1} used in Rounds 36-37 (round36_orbifold_tvtclass.py):
colours F = {1, 2, 3} with the trivial involution, the colour 1 a strict unit (a 6j-symbol with an edge-end meeting
wings (1, a, b) with a != b, in particular (1, 1, a) with a != 1, vanishes; |1 1 1; 1 1 1| = 1, w(1) = 1); variables:
the 21 other 6j-classes W0..W20, the weights w1, w2 (colours 2, 3) and t0, t1, t2 (twisted cells of colour 1, 2, 3);
with TV3RULE=weak only (1, 1, a) is killed (35 classes).  Only the
Biedenharn-Elliott relations are imposed, so the normal form modulo a Groebner basis of I_BE is a T-invariant
(the argument of round-36-orbifold Theorem 3.1; the T move is local in a ball and twisted cells only carry t-factors).

Modes:
  ideal  OUT.sing [--char P]            write the Singular script computing std(I_BE) and its dimension
  sums   LTFILE OUT.txt                 state sums (Singular syntax), one per line "tw V <poly>"
  reduce SUMS.txt OUT.txt --std FILE      reduce the output of 'sums' modulo a basis written by 'ideal'
  nf     LTFILE OUT.txt [--char P] [--timeout S] [--std FILE]   state sums reduced modulo std(I_BE) (one Singular
                                        job; --std: the basis written by 'ideal', else std is recomputed)
"""
import argparse
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round25_kingtv_core import ColourSet, VarTable, king_ideal, dedupe, state_sum, poly_to_singular, Poly  # noqa
from round34_stable_twist import decode  # noqa: E402

F = ColourSet([1, 2, 3])


RULE = os.environ.get("TV3RULE", "unit")


def admissible(key):
    """unit rule (default): an edge-end with wings (1, a, b) needs a = b (colour 1 is a strict unit: triads (1,1,a)
    with a != 1 and (1,a,b) with a != b vanish); weak rule (TV3RULE=weak): only (1,1,a), a != 1, vanishes (King's
    literal tv~_{2,1} assumption, which for two colours is the same as the unit rule)."""
    c01, c02, c03, c12, c13, c23 = [F.labels[i] for i in key]
    col = {(0, 1): c01, (0, 2): c02, (0, 3): c03, (1, 2): c12, (1, 3): c13, (2, 3): c23}
    for s in range(4):
        cs = [c for (x, y), c in col.items() if s in (x, y)]
        n1 = cs.count(1)
        if n1 == 2:
            return False
        if RULE == "unit" and n1 == 1:
            o = [c for c in cs if c != 1]
            if o[0] != o[1]:
                return False
    return True


ALLC = F.all_classes()
ZERO = frozenset(k for k in ALLC if not admissible(k))
ONE = frozenset([F.king_key(1, 1, 1, 1, 1, 1)])
WCL = [k for k in ALLC if k not in ZERO and k not in ONE]
VT = VarTable(F, Wclasses=WCL)
NAMES = ['W%d' % i for i in range(len(WCL))] + ['w0', 'w1', 'w2', 't0', 't1', 't2']
FIXED = {VT.widx[F.worbit(1)]: 1}
RINGVARS = ",".join(['W%d' % i for i in range(len(WCL))] + ['w1', 'w2', 't0', 't1', 't2'])


def to_poly(code):
    V, partner, perm = decode(code)
    pd = [{t: perm[h][t] for t in range(4) if t != h % 4} for h in range(4 * V)]
    P = Poly(V, partner, pd)
    P.validate()
    return P


def be_gens():
    gens = dedupe(king_ideal(VT, zero_classes=ZERO, one_classes=ONE, fixed=FIXED, which=('BE',)))
    return sorted({poly_to_singular(g, NAMES) for _, _, g in gens})


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode")
    ap.add_argument("args", nargs="*")
    ap.add_argument("--char", type=int, default=32003)
    ap.add_argument("--timeout", type=int, default=1800)
    ap.add_argument("--std", default=None, help="nf: read a precomputed reduced Groebner basis (written by 'ideal')")
    a = ap.parse_args()
    if a.mode == "ideal":
        g = be_gens()
        s = ["option(redSB); option(redTail);", "ring r = %d, (%s), dp;" % (a.char, RINGVARS),
             "ideal I = " + ",".join(g) + ";", "int t0 = timer;", "ideal G = std(I);",
             "print(\"SIZE \" + string(size(G)));", "print(\"TIME \" + string(timer - t0));",
             "print(\"DIM \" + string(dim(G)));",
             "write(\":w %s.std\", G);" % a.args[0], "quit;"]
        open(a.args[0], "w").write("\n".join(s) + "\n")
        print("BE generators:", len(g), "variables:", RINGVARS.count(",") + 1)
        return
    if a.mode == "reduce":   # reduce precomputed state sums ('sums' output) modulo the basis in --std
        rows = [ln.split(None, 2) for ln in open(a.args[0]) if len(ln.split(None, 2)) == 3]
        script = ["option(redSB); option(redTail);", "ring r = %d, (%s), dp;" % (a.char, RINGVARS),
                  "execute(\"ideal G = \" + read(\"%s\") + \";\");" % a.std, "attrib(G, \"isSB\", 1);"]
        for i, (_, _, sm) in enumerate(rows):
            script.append("poly p = %s; print(\"NF %d\"); reduce(p, G); kill p;" % (sm.strip(), i))
        script.append("quit;")
        with tempfile.NamedTemporaryFile('w', suffix='.sing', delete=False) as fh:
            fh.write("\n".join(script) + "\n")
            path = fh.name
        out = subprocess.run(["Singular", "-q", path], capture_output=True, text=True, timeout=a.timeout).stdout
        os.unlink(path)
        nf, cur = {}, None
        for line in out.splitlines():
            if line.startswith("NF "):
                cur = int(line[3:])
                continue
            if cur is not None and line.strip():
                nf[cur] = line.strip()
                cur = None
        with open(a.args[1], "w") as fh:
            for i, (tw, V, _) in enumerate(rows):
                fh.write("%s %s %s\n" % (tw, V, nf.get(i, "?")))
        return
    items = []
    for ln in open(a.args[0]):
        p = ln.split()
        if len(p) >= 4:
            items.append((int(p[0]), int(p[1]), " ".join(p[2:])))
    sums = []
    for tw, V, code in items:
        P = to_poly(code)
        assert sum(P.twisted()) == tw
        sums.append(poly_to_singular(state_sum(P, VT, zero_classes=ZERO, one_classes=ONE, fixed=FIXED), NAMES))
    if a.mode == "sums":
        with open(a.args[1], "w") as fh:
            for (tw, V, code), s in zip(items, sums):
                fh.write("%d %d %s\n" % (tw, V, s))
        return
    g = be_gens()
    script = ["option(redSB); option(redTail);", "ring r = %d, (%s), dp;" % (a.char, RINGVARS)]
    if a.std:   # the basis written by mode 'ideal' (same ring and ordering); declared a standard basis
        script += ["execute(\"ideal G = \" + read(\"%s\") + \";\");" % a.std, "attrib(G, \"isSB\", 1);"]
    else:
        script += ["ideal I = " + ",".join(g) + ";", "ideal G = std(I);"]
    script += ["print(\"SIZE \" + string(size(G)));"]
    for i, sm in enumerate(sums):
        script.append("poly p = %s; print(\"NF %d\"); reduce(p, G); kill p;" % (sm, i))
    script.append("quit;")
    with tempfile.NamedTemporaryFile('w', suffix='.sing', delete=False) as fh:
        fh.write("\n".join(script) + "\n")
        path = fh.name
    out = subprocess.run(["Singular", "-q", path], capture_output=True, text=True, timeout=a.timeout).stdout
    os.unlink(path)
    nf, cur = {}, None
    for line in out.splitlines():
        if line.startswith("NF "):
            cur = int(line[3:])
            continue
        if cur is not None and line.strip():
            nf[cur] = line.strip()
            cur = None
    with open(a.args[1], "w") as fh:
        for i, (tw, V, code) in enumerate(items):
            fh.write("%d %d %s\n" % (tw, V, nf.get(i, "?")))


if __name__ == "__main__":
    main()
