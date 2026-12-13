#!/usr/bin/env python3
# Round 29 `fourlabel` (analysis of the (+++-) p = 5 triangle-rule components, report §5.2). Usage: see the
# Reproduction section of research/round-29-fourlabel.md.
# test the "Hamiltonian-path sign twist": flip t(x) and negate V(K) on classes whose x-edges form a
# Hamiltonian path of the tetrahedral graph; check the Round 25 templates (U, T1, Lt, T) at the result.
import sys, itertools
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import round29_fourlabel_points as P
from round27_nullsector_core import Point, fib5_point
from round27_nullsector_verp import check_small_templates, check_T_fast
canon = P.canon
# positions (a,b,d,c,e,f) of the canonical colouring tuple -> K4 edges (stars = node triads)
EDGES = [(1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4)]
def ham_path(col, x):
    E = [EDGES[i] for i in range(6) if col[i] == x]
    if len(E) != 3: return False
    deg = {v: 0 for v in (1, 2, 3, 4)}
    for u, v in E: deg[u] += 1; deg[v] += 1
    return sorted(deg.values()) == [1, 1, 2, 2]     # 3 edges, connected, no vertex of degree 3 or 0 -> path
def twist(q, x):
    F = q.F
    Vv = {}
    for key in itertools.product(range(q.m), repeat=6):
        if canon(key) != key: continue
        v = q.V(key)
        if v:
            Vv[key] = F.neg_t[v] if hasattr(F, 'neg_t') and ham_path(key, x) else v
    t = list(q.t); t[x] = F.mul(F(-1), t[x])
    return Point(F, q.m, Vv, list(q.w), t, name=q.name + "|tw%d" % x)
def check(q):
    r = check_small_templates(q)
    return (r["U"][1], r["T1"][1], r["Lt"][1], check_T_fast(q)[1])
A = fib5_point(w1=3, sgn=1)
F = A.F
cases = []
for om in (1, -1):
    for eps in (1, -1):
        cases.append(("Fib5xVecZ2 om=%d eps=%d" % (om, eps), P.product_pt(A, P.vecz2_pt(F, om, eps))))
for s2 in (1, -1):
    cases.append(("Fib5xFib5 sgn2=%d" % s2, P.product_pt(A, fib5_point(w1=1, sgn=s2))))
for nm, q in cases:
    print(nm, "t", [F.fmt(x) for x in q.t], "untwisted", check(q), flush=True)
    for x in range(1, q.m):
        qq = twist(q, x)
        nh = sum(1 for key in itertools.product(range(q.m), repeat=6) if canon(key) == key and q.V(key) and ham_path(key, x))
        print("   twist label", x, "ham-path classes", nh, "violations U,T1,Lt,T =", check(qq), flush=True)
