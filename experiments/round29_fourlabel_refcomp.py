#!/usr/bin/env python3
# Round 29 `fourlabel` (analysis of the (+++-) p = 5 triangle-rule components, report §5.2). Usage: see the
# Reproduction section of research/round-29-fourlabel.md.
import sys, re, itertools, json
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import round29_fourlabel_points as P
from round27_nullsector_core import GF, Point, node_triads, fib5_point, SP, statesum, test_set
from round28_charp_identify import solve_prime
canon = P.canon
chart, outf, which, ncl = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
txt = open(chart).read(); p = int(re.search(r"ring r = (\d+),", txt).group(1))
classes = P.parse_classes(txt); m = 1 + max(max(k) for k in classes.values())
out = open(outf).read()
primes = re.findall(r"@@PRIME (\d+) vdim (-?\d+) : (.*)", out)
F = GF(p, 2)
i, v, g = [x for x in primes if int(x[0]) == which][0]
val = solve_prime(g.split(","), F)[0]
Vv = {classes[k]: val.get("W%d" % k, 0) for k in classes}
w = [val.get("w%d" % x, F(1)) for x in range(m)]
pt = Point(F, m, {k: x for k, x in Vv.items() if x}, w, [F(s) for s in (1, 1, 1, -1)], name="p")
tests = [(nm, d) for nm, d, meta in test_set(fqw_max=0, with_enum=False) if nm in P.KEEP]
sps = [(nm, SP(d, nm)) for nm, d in tests]
for T, cl in P.components(pt):
    if len(cl) != ncl: continue
    print("triads", ["".join(map(str, t)) for t in T], "w", [F.fmt(x) for x in w])
    for k in cl: print("  V", k, F.fmt(pt.V(k)))
    sub = P.restrict(pt, cl)
    Z = {nm: F.fmt(statesum(S, sub)) for nm, S in sps}
    A = fib5_point(w1=3, sgn=1)
    ZA = {nm: F.fmt(statesum(S, A)) for nm, S in sps}
    print("Z component:", Z)
    print("Z Fib5     :", ZA)
    print("equal on all:", Z == ZA)
