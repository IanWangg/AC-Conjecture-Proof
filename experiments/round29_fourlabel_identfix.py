#!/usr/bin/env python3
# Round 29 `fourlabel` (analysis of the (+++-) p = 5 triangle-rule components, report §5.2). Usage: see the
# Reproduction section of research/round-29-fourlabel.md.
# re-identify the pure-null components left unidentified, on the restricted component (the merge test of
# round29_fourlabel_points.identify_deep was applied to the whole point, where type-(i) components share labels)
import sys, re, json, collections
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import round29_fourlabel_points as P
from round27_nullsector_core import GF, Point
from round28_charp_identify import solve_prime
chart, outf, identf, signs = sys.argv[1:5]
txt = open(chart).read(); p = int(re.search(r"ring r = (\d+),", txt).group(1))
classes = P.parse_classes(txt); m = 1 + max(max(k) for k in classes.values())
primes = {int(i): g for i, v, g in re.findall(r"@@PRIME (\d+) vdim (-?\d+) : (.*)", open(outf).read())}
F = GF(p, 2); ts = [1 if c == '+' else -1 for c in signs]
res = collections.Counter(); done = 0
for ln in open(identf):
    d = json.loads(ln)
    todo = [c for c in d['components'] if c['B'] == ['0'] and not c.get('ident')]
    if not todo: continue
    val = solve_prime(primes[d['prime']].split(","), F)[0]
    Vv = {classes[k]: val.get("W%d" % k, 0) for k in classes}
    w = [val.get("w%d" % x, F(1)) for x in range(m)]
    pt = Point(F, m, {k: x for k, x in Vv.items() if x}, w, [F(s) for s in ts], name="p")
    for T, cl in P.components(pt):
        tri = ["".join(map(str, t)) for t in T]
        if not any(tri == c['triads'] for c in todo): continue
        sub = P.restrict(pt, cl)
        idn = P.identify_deep(sub, cl, F, p)
        k = (' '.join(tri), len(cl), (idn[0].get('ref') or 'refinement of %s' % (idn[0]['refinement_of'][0].get('ref'))) if idn else 'none')
        res[k] += 1
    done += 1
for k, v in res.most_common(): print(v, k)
print('records', done)
