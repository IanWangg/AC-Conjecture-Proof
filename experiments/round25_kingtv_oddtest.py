#!/usr/bin/env python3
"""Round 25 kingtv: hypothesis of Proposition D.  In the CRT component t = eps (optionally with the
weights specialised), check whether every 6j-class having a slot (a,b,d) with
eps(a)eps(b)eps(d) = -1 reduces to 0 modulo I_{F,eps}.

  python3 round25_kingtv_oddtest.py <colourset> <signs> [char] [w0,w1,...]
"""
import sys, os, subprocess, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round25_kingtv_core import VarTable, king_ideal, dedupe, poly_to_singular
from round25_kingtv_pipeline import colourset
SLOT = {0: (0, 1, 2), 1: (0, 3, 4), 2: (1, 3, 5), 3: (2, 4, 5)}
cs = sys.argv[1]; signs = sys.argv[2]; char = int(sys.argv[3]) if len(sys.argv) > 3 else 0
wv = sys.argv[4] if len(sys.argv) > 4 else None
F = colourset(cs); VT = VarTable(F)
eps = {}
fixed = {}
for o, sg in zip(VT.worbs, signs):
    fixed[VT.tidx[o]] = 1 if sg == '+' else -1
    eps[o] = 1 if sg == '+' else -1
if wv:
    for o, v in zip(VT.worbs, wv.split(',')):
        fixed[VT.widx[o]] = int(v)
names = VT.names()
gens = dedupe(king_ideal(VT, fixed=fixed))
gstr = sorted({poly_to_singular(g, names) for _, _, g in gens} - {"0"})
odd = []
for i, k in enumerate(VT.Wclasses):
    cols = [F.labels[j] for j in k]
    for s in range(4):
        pr = 1
        for j in SLOT[s]:
            pr *= eps[F.worbit(cols[j])]
        if pr == -1:
            odd.append("W%d" % i); break
lines = ["ring r = %d, (%s), dp;" % (char, ",".join(names)), "ideal I = " + ",\n".join(gstr) + ";",
         "ideal G = std(I);", "ideal O = %s;" % (",".join(odd) if odd else "0"),
         'print("odd classes: %d"); print("nonzero after reduction: " + string(size(reduce(O, G))));' % len(odd)]
lines.append("quit;")
import tempfile
p = os.path.join(tempfile.gettempdir(), 'kingtv_oddtest_%s_%s.sing' % (cs, signs.replace('+','p').replace('-','m')))
open(p, 'w').write("\n".join(lines) + "\n")
out = subprocess.run(["Singular", "-q", "--no-warn", p], capture_output=True, text=True, timeout=3000).stdout
print(cs, signs, wv, out.strip().replace("\n", " | "))
