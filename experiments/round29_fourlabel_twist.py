#!/usr/bin/env python3
# Round 29 `fourlabel` (analysis of the (+++-) p = 5 triangle-rule components, report §5.2). Usage: see the
# Reproduction section of research/round-29-fourlabel.md.
# analyse the unidentified 19-class pure-null component of tri (+++-) p=5 D(W70): compare with Fib5 x VecZ2 products
import sys, re, itertools, json
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import round29_fourlabel_points as P
from round27_nullsector_core import GF, Point, node_triads, fib5_point
from round28_charp_identify import solve_prime, gauge_solvable
canon = P.canon
chart, outf, which = sys.argv[1], sys.argv[2], int(sys.argv[3])
txt = open(chart).read(); p = int(re.search(r"ring r = (\d+),", txt).group(1))
classes = P.parse_classes(txt); m = 1 + max(max(k) for k in classes.values())
ringvars = re.search(r"ring r = \d+, \(([^)]*)\)", txt).group(1).split(",")
out = open(outf).read()
primes = re.findall(r"@@PRIME (\d+) vdim (-?\d+) : (.*)", out)
F = GF(p, 2)
tsign = [1, 1, 1, -1]
i, v, g = [x for x in primes if int(x[0]) == which][0]
val = solve_prime(g.split(","), F)[0]
Vv = {classes[k]: val.get("W%d" % k, 0) for k in classes}
w = [val.get("w%d" % x, F(1)) for x in range(m)]
pt = Point(F, m, {k: x for k, x in Vv.items() if x}, w, [F(s) for s in tsign], name="p")
comps = P.components(pt)
for T, cl in comps:
    if len(cl) != 19: continue
    print("component triads", ["".join(map(str, t)) for t in T], "w", [F.fmt(x) for x in w])
    for k in cl: print("  V", k, F.fmt(pt.V(k)))
    for n in range(1, 5):
        for sgn in (1, -1):
            A = fib5_point(w1=n, sgn=sgn)
            for om in (1, -1):
                for eps in (1, -1):
                    q = P.product_pt(A, P.vecz2_pt(A.F, om, eps))
                    for sig in itertools.permutations(range(4)):
                        if any(q.w[j] != pt.w[sig[j]] for j in range(4)): continue
                        rat = []; ok = True; image = set()
                        for key in itertools.product(range(4), repeat=6):
                            if canon(key) != key: continue
                            y = q.V(key); kk = canon(tuple(sig[c] for c in key)); x = pt.V(kk) if kk in cl else 0
                            if (x == 0) != (y == 0): ok = False; break
                            if x:
                                image.add(kk); r = F.mul(x, F.inv(y)); rat.append((key, kk, F.fmt(r)))
                        if not ok: continue
                        vals = sorted({r for _, _, r in rat})
                        pm = all(r in ('1', '-1') for _, _, r in rat)
                        gs = gauge_solvable([(node_triads(kk), 0 if r == '1' else 1) for _, kk, r in rat]) if pm else None
                        print("ref n=%d sgn=%d om=%d eps=%d sig=%s tref=%s ratios=%s pm=%s gauge=%s" % (n, sgn, om, eps, sig, [F.fmt(x) for x in q.t], vals, pm, gs))
                        if pm and not gs:
                            for key, kk, r in rat: print("     ", key, kk, r)

# state sums: twisted component vs. the untwisted product (n=3, sgn=1, om=1, eps=1) and the other three products
from round27_nullsector_core import SP, statesum, test_set
tests = [(nm, d) for nm, d, meta in test_set(fqw_max=0, with_enum=False) if nm in P.KEEP]
sps = [(nm, SP(d, nm)) for nm, d in tests]
for T, cl in comps:
    if len(cl) != 19: continue
    sub = P.restrict(pt, cl)
    A = fib5_point(w1=3, sgn=1)
    res = {"twisted": {nm: F.fmt(statesum(S, sub)) for nm, S in sps}}
    for om in (1, -1):
        for eps in (1, -1):
            q = P.product_pt(A, P.vecz2_pt(A.F, om, eps))
            res["prod_om%d_eps%d" % (om, eps)] = {nm: F.fmt(statesum(S, q)) for nm, S in sps}
    names = [nm for nm, _ in sps]
    print("%-14s" % "polyhedron", " ".join("%-14s" % k for k in res))
    for nm in names:
        print("%-14s" % nm, " ".join("%-14s" % res[k][nm] for k in res))
    json.dump(res, open('twist_sums.json', 'w'))
