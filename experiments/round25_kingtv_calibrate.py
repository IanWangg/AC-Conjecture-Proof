#!/usr/bin/env python3
"""Round 25 kingtv: calibration against King, arXiv math/0509187, Sections 7-8 (tv~_{2,1}).

Setting (King p.11): F = {1,2}, trivial involution, G = {*}; simplifying assumptions: the 6j-symbol
vanishes if some true edge at the vertex meets exactly two wings of colour 1; w(1) = 1 and
|11 11 11| = 1.  Variables ordered (degrevlex) |12 12 21| > |22 11 22| > |22 12 22| > |22 22 22| > w(2).

Checks: (i) our Biedenharn-Elliott generators equal King's 12 printed generators (as a set, up to
sign); (ii) normal forms of our state sums of King's lens-space spines equal King's printed normal
forms (p.15).  Run:  python3 experiments/round25_kingtv_calibrate.py
"""
import os
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round25_kingtv_core import (ColourSet, VarTable, king_ideal, dedupe, state_sum, from_matveev,
                                 poly_to_singular, PAIRPOS)
from round25_kingtv_data import KING_L72, KING_L83, KING_L83_L72, KING_L83_L83

F = ColourSet([1, 2])
# classes: admissible iff no edge-end (slot) has exactly two wings of colour 1


def admissible(key):
    c01, c02, c03, c12, c13, c23 = [F.labels[i] for i in key]
    col = {(0, 1): c01, (0, 2): c02, (0, 3): c03, (1, 2): c12, (1, 3): c13, (2, 3): c23}
    for s in range(4):
        n1 = sum(1 for (x, y), c in col.items() if s in (x, y) and c == 1)
        if n1 == 2:
            return False
    return True


allc = F.all_classes()
zero = frozenset(k for k in allc if not admissible(k))
one = frozenset([F.king_key(1, 1, 1, 1, 1, 1)])
order = [F.king_key(1, 1, 2, 2, 2, 1), F.king_key(2, 1, 2, 2, 1, 2), F.king_key(2, 1, 2, 2, 2, 2),
         F.king_key(2, 2, 2, 2, 2, 2)]
assert set(order) == set(allc) - zero - one, (set(allc) - zero - one)
VT = VarTable(F, Wclasses=order)
names = ['A', 'B', 'C', 'D', 'w1', 'w2', 't1', 't2']   # A=|12 12 21| B=|22 11 22| C=|22 12 22| D=|22 22 22|
iw1 = VT.widx[F.worbit(1)]
fixed = {iw1: 1}
gens = dedupe(king_ideal(VT, zero_classes=zero, one_classes=one, fixed=fixed, which=('BE',)))
gstr = sorted({poly_to_singular(g, names) for _, _, g in gens})
print("number of distinct BE generators:", len(gstr))
for s in gstr:
    print("   ", s)

# King's 12 generators (p.11), transcribed with A=|12 12 21|, B=|22 11 22|, C=|22 12 22|, D=|22 22 22|
# (re-read from 300 dpi renderings of p.11; the pdftotext extraction loses exponent positions)
KING12 = [
    "D^2-C^3-w2*D^3", "C^2-C^2*B-w2*D^2*C", "C*B-w2*C^3", "B*A-w2*B^2*A", "C*A-w2*C^2*A",
    "B^2-B*A^2", "A^2-B^3-w2*C^3", "A-w2*A^3", "-C*B^2-w2*D*C^2", "D*C-w2*D*C^2", "C^2-C*A^2",
    "C^2-w2*C^2*B"]

LENS = [("L(7,2)", KING_L72), ("L(8,3)", KING_L83), ("L(8,3)#L(8,3)", KING_L83_L83),
        ("L(8,3)#L(7,2)", KING_L83_L72)]
KING_NF = {
    "L(7,2)": "w2^3*D^2-C^2+D*C+1",
    "L(8,3)": "w2^3*D^2+2*C^2-D*C+1",
    "L(8,3)#L(8,3)": "w2^3*D^2+3*B^2+7*C^2-6*D*C+1",
    "L(8,3)#L(7,2)": "w2^3*D^2+B^2+9*C^2-6*D*C+1",
}

sums = {}
for nm, code in LENS:
    P = from_matveev(code)
    assert not any(P.twisted())
    sums[nm] = poly_to_singular(state_sum(P, VT, zero_classes=zero, one_classes=one, fixed=fixed), names)

script = ["option(redSB); option(redTail);",
          "ring r = 0, (A,B,C,D,w2), dp;",
          "ideal I = " + ",".join(gstr) + ";",
          "ideal K = " + ",".join(KING12) + ";",
          "ideal GI = std(I); ideal GK = std(K);",
          'print("size GI"); size(GI); print("size GK"); size(GK);',
          'print("I in K"); size(reduce(I,GK)); print("K in I"); size(reduce(K,GI));']
for nm, _ in LENS:
    script.append("poly p = " + sums[nm] + ";")
    script.append("poly q = " + KING_NF[nm] + ";")
    script.append('print("NF %s"); reduce(p,GI); print("diff_to_King"); reduce(p,GI)-q;' % nm)
script.append("quit;")
with tempfile.NamedTemporaryFile('w', suffix='.sing', delete=False) as fh:
    fh.write("\n".join(script) + "\n")
    path = fh.name
out = subprocess.run(["Singular", "-q", path], capture_output=True, text=True).stdout
os.unlink(path)
print(out)

# epsilon-invariant check (King p.15: tv~_{2,1} specialises to Matveev's epsilon-invariant at
# A = eps^(-1/2), B = C = eps^(-1), D = -eps^(-2), w2 = eps, eps^2 = eps + 1; eps(L(7,2)) = eps(L(8,3)) = 1+eps)
import re
eps = (1 + 5 ** 0.5) / 2
VAL = {"A": eps ** -0.5, "B": 1 / eps, "C": 1 / eps, "D": -eps ** -2, "w2": eps}


def ev(poly):
    expr = poly.replace("^", "**")
    return eval(expr, {}, dict(VAL))


nfs = {}
cur = None
for line in out.splitlines():
    if line.startswith("NF "):
        cur = line[3:].strip()
        continue
    if cur is not None and line.strip() and not line.startswith("diff"):
        nfs[cur] = line.strip()
        cur = None
print("epsilon evaluation (1+eps = %.6f):" % (1 + eps))
for nm, _ in LENS:
    print("   %-15s ours: %.6f   King printed: %.6f" % (nm, ev(nfs[nm]), ev(KING_NF[nm])))
